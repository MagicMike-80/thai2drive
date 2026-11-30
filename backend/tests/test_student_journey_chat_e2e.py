"""End-to-end: memory from turn 1 reaches the prompt in turn 2 (stub LLM, fake Mongo, no network)."""
import asyncio
import os
import sys
import types
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from test_teacher_chat_conversation_first import tc, _Db, _Col  # noqa: E402


class _JourneyCol:
    def __init__(self):
        self.docs = {}

    async def find_one(self, query):
        doc = self.docs.get(query["_id"])
        return dict(doc) if doc else None

    async def update_one(self, query, update, upsert=False):
        self.docs.setdefault(query["_id"], {}).update(update["$set"])


def _turn(message, journey_col, device_id="dev-1", language="no"):
    captured = {}

    async def fake_completion(messages, require_vision=False):
        captured["system"] = messages[0]["content"]
        reply = "Ok. Hvem kommer fra høyre?"
        return types.SimpleNamespace(
            choices=[types.SimpleNamespace(message=types.SimpleNamespace(content=reply))]
        )

    request = tc.TeacherChatRequest(message=message, language=language, mode="normal_chat", device_id=device_id)
    with patch.object(tc, "_db", _Db()), patch.object(tc, "_chat_col", _Col()), patch.object(
        tc, "_journey_col", journey_col
    ), patch.object(tc, "LLM_KEY", "test"), patch.object(tc, "_completion_with_fallback", new=fake_completion):
        asyncio.run(tc.teacher_chat(request))
    return captured.get("system", "")


class JourneyE2ETests(unittest.TestCase):
    def test_turn_one_memory_reaches_turn_two_prompt(self):
        col = _JourneyCol()
        first = _turn("Jeg skjønner ikke vikeplikt, jeg orker ikke mer", col)
        self.assertIn("ELEVENS REISE", first)  # rules present even for a new student
        self.assertNotIn("Sist snakket vi sammen", first)
        self.assertIn("device:dev-1", col.docs)
        second = _turn("Hei igjen", col)
        self.assertIn("Sist snakket vi sammen", second)
        self.assertIn("vikeplikt", second)
        self.assertIn("ga opp", second)
        self.assertIn("Hvem kommer fra høyre?", second)

    def test_other_student_does_not_get_this_memory(self):
        col = _JourneyCol()
        _turn("Jeg skjønner ikke vikeplikt", col, device_id="dev-1")
        other = _turn("Hei", col, device_id="dev-2")
        self.assertNotIn("Sist snakket vi sammen", other)

    def test_chat_still_works_when_journey_store_fails(self):
        class _Broken:
            async def find_one(self, q):
                raise RuntimeError("db down")

            async def update_one(self, *a, **k):
                raise RuntimeError("db down")

        prompt = _turn("Hei", _Broken())
        self.assertIn("ELEVENS REISE", prompt)


if __name__ == "__main__":
    unittest.main()
