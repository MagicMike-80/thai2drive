"""Offline tests for admin insights (read-only analytics)."""
import asyncio
import sys
import unittest
from pathlib import Path

backend_dir = Path(__file__).resolve().parent.parent
project_dir = backend_dir.parent
for p in [str(backend_dir), str(project_dir)]:
    if p not in sys.path:
        sys.path.insert(0, p)

import admin_insights


class _Cursor:
    def __init__(self, rows):
        self.rows = list(rows)

    async def to_list(self, _n):
        return list(self.rows)

    def __aiter__(self):
        async def gen():
            for r in self.rows:
                yield r
        return gen()


class _Coll:
    """Returns canned rows; picks the set by a marker found in the pipeline text."""

    def __init__(self, canned=None, docs=None):
        self.canned = canned or []
        self.docs = docs or []

    def aggregate(self, pipeline):
        text = str(pipeline)
        for marker, rows in self.canned:
            if marker in text:
                return _Cursor(rows)
        return _Cursor([])

    def find(self, *_a, **_k):
        return _Cursor(self.docs)


class _Db:
    pass


class HardQuestionsTest(unittest.TestCase):
    def test_assembles_rows_with_text_and_common_wrong_answer(self):
        db = _Db()
        db.quiz_attempts = _Coll(canned=[
            ("'$group': {'_id': {'q'", [{"_id": {"q": "q1", "a": "B"}, "n": 7},
                                       {"_id": {"q": "q1", "a": "C"}, "n": 2}]),
            ("wrong_pct", [{"_id": "q1", "attempts": 10, "wrong": 9, "wrong_pct": 90.0},
                           {"_id": "ghost", "attempts": 6, "wrong": 3, "wrong_pct": 50.0}]),
        ])
        db.questions = _Coll(docs=[{"id": "q1", "category": "vikeplikt", "difficulty": "hard",
                                    "question": {"no": "Hvem har vikeplikt?"}}])
        out = asyncio.run(admin_insights.hard_questions(db, min_attempts=5, limit=10, include_unknown=True))
        self.assertEqual(out["count"], 2)
        first, second = out["items"]
        self.assertEqual(first["question_id"], "q1")
        self.assertEqual(first["wrong_pct"], 90.0)
        self.assertEqual(first["text"], "Hvem har vikeplikt?")
        self.assertEqual(first["most_common_wrong_answer"], "B")
        self.assertEqual(first["most_common_wrong_count"], 7)
        self.assertTrue(first["in_question_bank"])
        self.assertFalse(second["in_question_bank"])  # deleted/unknown question is flagged

    def test_unknown_questions_hidden_by_default_and_counted(self):
        db = _Db()
        db.quiz_attempts = _Coll(canned=[
            ("wrong_pct", [{"_id": "gone", "attempts": 9, "wrong": 9, "wrong_pct": 100.0},
                           {"_id": "q1", "attempts": 10, "wrong": 5, "wrong_pct": 50.0}]),
        ])
        db.questions = _Coll(docs=[{"id": "q1", "category": "skilt", "question": {"no": "A"}}])
        out = asyncio.run(admin_insights.hard_questions(db))
        self.assertEqual([i["question_id"] for i in out["items"]], ["q1"])
        self.assertEqual(out["hidden_unknown"], 1)
        shown = asyncio.run(admin_insights.hard_questions(db, include_unknown=True))
        self.assertEqual(shown["count"], 2)
        self.assertEqual(shown["hidden_unknown"], 0)

    def test_category_filter(self):
        db = _Db()
        db.quiz_attempts = _Coll(canned=[
            ("wrong_pct", [{"_id": "q1", "attempts": 10, "wrong": 9, "wrong_pct": 90.0},
                           {"_id": "q2", "attempts": 10, "wrong": 5, "wrong_pct": 50.0}]),
        ])
        db.questions = _Coll(docs=[
            {"id": "q1", "category": "skilt", "question": {"no": "A"}},
            {"id": "q2", "category": "vikeplikt", "question": {"no": "B"}},
        ])
        out = asyncio.run(admin_insights.hard_questions(db, category="vikeplikt"))
        self.assertEqual([i["question_id"] for i in out["items"]], ["q2"])


class StudentsOverviewTest(unittest.TestCase):
    def test_empty(self):
        db = _Db()
        db.quiz_attempts = _Coll()
        db.users = _Coll()
        out = asyncio.run(admin_insights.students_overview(db))
        self.assertEqual(out["count"], 0)

    def test_weakest_category_exam_and_inactive(self):
        db = _Db()
        db.quiz_attempts = _Coll(canned=[
            ("'attempts': {'$sum': 1}", [{"_id": "u1", "attempts": 3, "answered": 60,
                                          "correct": 45, "last_activity": "2020-01-01T00:00:00+00:00"}]),
            ("'$group': {'_id': {'u'", [{"_id": {"u": "u1", "c": "skilt"}, "q": 20, "ok": 19},
                                       {"_id": {"u": "u1", "c": "vikeplikt"}, "q": 20, "ok": 8}]),
            ("'$push'", [{"_id": "u1", "scores": [80, 90, 70]}]),
        ])
        db.users = _Coll(docs=[{"id": "u1", "email": "a@b.no", "name": "Somchai", "current_streak": 2}])
        out = asyncio.run(admin_insights.students_overview(db, inactive_days=7))
        s = out["items"][0]
        self.assertEqual(s["accuracy_pct"], 75.0)
        self.assertEqual(s["weakest_category"]["category"], "vikeplikt")
        self.assertEqual(s["exam"], {"count": 3, "average": 80.0})
        self.assertTrue(s["inactive"])


class RoutesRequireAdminTest(unittest.TestCase):
    def test_insight_routes_registered_and_locked(self):
        import server
        paths = {getattr(r, "path", "") for r in server.app.routes}
        for p in ("/api/admin/insights/hard-questions",
                  "/api/admin/insights/students",
                  "/api/admin/insights/students/{user_id}/memory"):
            self.assertIn(p, paths)
        for route in server.app.routes:
            if "/admin/insights/" in getattr(route, "path", ""):
                calls = [d.call for d in route.dependant.dependencies]
                self.assertIn(server.require_admin, calls, route.path)


if __name__ == "__main__":
    unittest.main()
