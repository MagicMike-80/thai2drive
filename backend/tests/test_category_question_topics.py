"""Offline tests: extract route bodies without importing server/startup or networking."""
import ast
import asyncio
from pathlib import Path
import re
import sys
from types import SimpleNamespace
from typing import Optional
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from category_question_topics import TOPIC_ALIASES, topic_availability
from fastapi import HTTPException


class Collection:
    def __init__(self, batches):
        self.batches = list(batches)
        self.pipelines = []

    def aggregate(self, pipeline):
        self.pipelines.append(pipeline)
        rows = self.batches.pop(0) if self.batches else []

        async def to_list(length):
            return rows

        return SimpleNamespace(to_list=to_list)


def routes(collection):
    source = Path(__file__).resolve().parents[1] / "server.py"
    tree = ast.parse(source.read_text(encoding="utf-8-sig"))
    nodes = [n for n in tree.body if isinstance(n, ast.AsyncFunctionDef)
             and n.name in ("get_random_questions", "get_question_topics")]
    for node in nodes:
        node.decorator_list = []
    consumed = []

    async def consume(*args):
        consumed.append(args)
        return 3

    eligibility = {"active": {"$ne": False}, "id": {"$nin": ["held"]}}
    namespace = dict(Optional=Optional, re=re, HTTPException=HTTPException,
                     Query=lambda default=None, **kw: default,
                     Header=lambda default=None, **kw: default,
                     Depends=lambda arg: None, optional_auth=None,
                     db=SimpleNamespace(questions=collection),
                     usage_mod=SimpleNamespace(check_and_consume=consume),
                     AVAILABLE_QUESTION_FILTER=eligibility,
                     IMAGE_ONLY_FILTER={**eligibility, "bildeUrl": {"$exists": True, "$nin": [None, ""]}},
                     normalize_question=lambda question: question)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), "exec"), namespace)
    return namespace, consumed


class TopicTests(unittest.TestCase):
    def test_availability_uses_eligibility_and_merges_aliases_without_guessing(self):
        collection = Collection([[
            {"_id": {"topic": "lane_positioning", "category": "Situations"}, "count": 2},
            {"_id": {"topic": "positioning_lane", "category": "Situations"}, "count": 3},
            {"_id": {"topic": "other_topics", "category": "Safety"}, "count": 88},
            {"_id": {"category": "Road Rules"}, "count": 7},
        ]])
        ns, consumed = routes(collection)
        result = asyncio.run(ns["get_question_topics"]())
        self.assertEqual(result["topics"]["positioning_lane"], 5)
        self.assertEqual(sum(result["topics"].values()), 5)
        self.assertEqual(result["categories"], {"Situations": 5, "Safety": 88, "Road Rules": 7})
        self.assertEqual(collection.pipelines[0][0]["$match"], ns["IMAGE_ONLY_FILTER"])
        self.assertEqual(consumed, [])

    def test_each_topic_filters_exact_stored_aliases_and_preserves_usage_gate(self):
        for topic, aliases in TOPIC_ALIASES.items():
            with self.subTest(topic=topic):
                collection = Collection([[{"id": "correct"}]])
                ns, consumed = routes(collection)
                result = asyncio.run(ns["get_random_questions"](topic=topic, count=10, has_image=True, x_device_id="test"))
                self.assertEqual(result, [{"id": "correct"}])
                match = collection.pipelines[0][0]["$match"]
                self.assertEqual(match["learning_area_id"]["$in"], list(aliases))
                self.assertEqual(match["active"], {"$ne": False})
                self.assertEqual(match["id"], {"$nin": ["held"]})
                self.assertIn("bildeUrl", match)
                self.assertEqual(collection.pipelines[0][1], {"$sample": {"size": 3}})
                self.assertEqual(len(consumed), 1)

    def test_strict_empty_results_never_fall_back_to_mixed_questions(self):
        for extra in ({"topic": "interaction"}, {"strict_category": True}):
            collection = Collection([[], [{"id": "unrelated"}]])
            ns, _ = routes(collection)
            result = asyncio.run(ns["get_random_questions"](category="Road Rules", has_image=True, **extra))
            self.assertEqual(result, [])
            self.assertEqual(len(collection.pipelines), 1)

    def test_legacy_category_fallback_unchanged(self):
        collection = Collection([[], [{"id": "mixed"}]])
        ns, _ = routes(collection)
        result = asyncio.run(ns["get_random_questions"](category="Road Rules", has_image=True))
        self.assertEqual(result, [{"id": "mixed"}])
        self.assertEqual(len(collection.pipelines), 2)

    def test_bad_topic_or_exam_combo_rejected_before_consumption(self):
        for args in ({"topic": "unknown"}, {"topic": ""}, {"topic": "interaction", "mode": "exam"}):
            collection = Collection([])
            ns, consumed = routes(collection)
            with self.assertRaises(HTTPException) as caught:
                asyncio.run(ns["get_random_questions"](x_device_id="test", **args))
            self.assertEqual(caught.exception.status_code, 422)
            self.assertEqual(consumed, [])
            self.assertEqual(collection.pipelines, [])


if __name__ == "__main__":
    unittest.main()
