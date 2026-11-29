"""Admin insights: read-only analytics for the admin panel.

Three views, all derived from data the app already stores (quiz_attempts, users,
user_mistakes, questions). Nothing here writes to the database.

- hard_questions:   questions students get wrong most often
- students_overview: per-student progress, weakest topic and inactivity
- student_memory:   what Michael AI "remembers" about one student
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Optional


def _parse_dt(value: Any) -> Optional[datetime]:
    if not value:
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)
    except ValueError:
        return None


def _days_since(value: Any, now: Optional[datetime] = None) -> Optional[int]:
    dt = _parse_dt(value)
    if dt is None:
        return None
    now = now or datetime.now(timezone.utc)
    return max(0, (now - dt).days)


async def hard_questions(db, *, min_attempts: int = 5, limit: int = 50,
                         category: Optional[str] = None,
                         include_unknown: bool = False) -> dict:
    """Questions with the highest share of wrong answers (min_attempts filters noise)."""
    min_attempts = max(1, int(min_attempts))
    limit = max(1, min(int(limit), 200))

    match: dict = {"questions_answered.question_id": {"$nin": [None, ""]},
                   "questions_answered.is_correct": {"$type": "bool"}}
    pipeline = [
        {"$unwind": "$questions_answered"},
        {"$match": match},
        {"$group": {
            "_id": "$questions_answered.question_id",
            "attempts": {"$sum": 1},
            "wrong": {"$sum": {"$cond": ["$questions_answered.is_correct", 0, 1]}},
        }},
        {"$match": {"attempts": {"$gte": min_attempts}}},
        {"$addFields": {"wrong_pct": {"$multiply": [{"$divide": ["$wrong", "$attempts"]}, 100]}}},
        {"$sort": {"wrong_pct": -1, "attempts": -1}},
        {"$limit": 500},
    ]
    rows = await db.quiz_attempts.aggregate(pipeline).to_list(500)
    ids = [r["_id"] for r in rows]

    qdocs = {}
    if ids:
        async for q in db.questions.find(
            {"id": {"$in": ids}},
            {"_id": 0, "id": 1, "category": 1, "difficulty": 1, "question": 1},
        ):
            qdocs[q["id"]] = q

    # Most common wrong answer per question (helps tell a bad explanation from a trap option).
    common_wrong: dict = {}
    if ids:
        wrong_pipeline = [
            {"$unwind": "$questions_answered"},
            {"$match": {"questions_answered.question_id": {"$in": ids},
                        "questions_answered.is_correct": False,
                        "questions_answered.user_answer": {"$nin": [None, ""]}}},
            {"$group": {"_id": {"q": "$questions_answered.question_id",
                                "a": "$questions_answered.user_answer"},
                        "n": {"$sum": 1}}},
            {"$sort": {"n": -1}},
        ]
        async for w in db.quiz_attempts.aggregate(wrong_pipeline):
            common_wrong.setdefault(w["_id"]["q"], (w["_id"]["a"], w["n"]))

    items = []
    hidden_unknown = 0
    for r in rows:
        q = qdocs.get(r["_id"], {})
        if category and q.get("category") != category:
            continue
        if r["_id"] not in qdocs:
            hidden_unknown += 1
            if not include_unknown:
                continue
        text = (q.get("question") or {})
        text = text.get("no") if isinstance(text, dict) else str(text)
        top = common_wrong.get(r["_id"])
        items.append({
            "question_id": r["_id"],
            "text": (text or "")[:200],
            "category": q.get("category"),
            "difficulty": q.get("difficulty"),
            "attempts": r["attempts"],
            "wrong": r["wrong"],
            "wrong_pct": round(r["wrong_pct"], 1),
            "most_common_wrong_answer": top[0] if top else None,
            "most_common_wrong_count": top[1] if top else 0,
            "in_question_bank": r["_id"] in qdocs,
        })
        if len(items) >= limit:
            break
    return {"min_attempts": min_attempts, "count": len(items), "items": items,
            "include_unknown": include_unknown, "hidden_unknown": 0 if include_unknown else hidden_unknown}


async def students_overview(db, *, limit: int = 100, inactive_days: int = 7) -> dict:
    """Per-student accuracy, weakest category, last activity. Logged-in students only."""
    limit = max(1, min(int(limit), 500))
    inactive_days = max(1, int(inactive_days))

    totals = await db.quiz_attempts.aggregate([
        {"$match": {"user_id": {"$nin": [None, ""]}, "total_questions": {"$gt": 0}}},
        {"$group": {"_id": "$user_id",
                    "attempts": {"$sum": 1},
                    "answered": {"$sum": "$total_questions"},
                    "correct": {"$sum": "$correct_answers"},
                    "last_activity": {"$max": "$completed_at"}}},
        {"$sort": {"last_activity": -1}},
        {"$limit": limit},
    ]).to_list(limit)
    user_ids = [t["_id"] for t in totals]
    if not user_ids:
        return {"inactive_days": inactive_days, "count": 0, "items": []}

    users = {}
    async for u in db.users.find(
        {"id": {"$in": user_ids}},
        {"_id": 0, "id": 1, "email": 1, "name": 1, "first_name": 1,
         "current_streak": 1, "created_at": 1},
    ):
        users[u["id"]] = u

    weakest: dict = {}
    async for c in db.quiz_attempts.aggregate([
        {"$match": {"user_id": {"$in": user_ids}, "total_questions": {"$gt": 0},
                    "category": {"$nin": [None, "", "None"]}}},
        {"$group": {"_id": {"u": "$user_id", "c": "$category"},
                    "q": {"$sum": "$total_questions"},
                    "ok": {"$sum": "$correct_answers"}}},
        {"$match": {"q": {"$gte": 5}}},
    ]):
        pct = c["ok"] / c["q"] * 100
        cur = weakest.get(c["_id"]["u"])
        if cur is None or pct < cur["pct"]:
            weakest[c["_id"]["u"]] = {"category": c["_id"]["c"], "pct": round(pct, 1),
                                      "answered": c["q"]}

    exam_avg: dict = {}
    async for e in db.quiz_attempts.aggregate([
        {"$match": {"user_id": {"$in": user_ids}, "mode": "exam", "total_questions": 45,
                    "score_percentage": {"$type": "number"}}},
        {"$sort": {"completed_at": -1}},
        {"$group": {"_id": "$user_id", "scores": {"$push": "$score_percentage"}}},
    ]):
        last5 = e["scores"][:5]
        exam_avg[e["_id"]] = {"count": len(last5),
                              "average": round(sum(last5) / len(last5), 1)}

    now = datetime.now(timezone.utc)
    items = []
    for t in totals:
        uid = t["_id"]
        u = users.get(uid, {})
        days = _days_since(t.get("last_activity"), now)
        items.append({
            "user_id": uid,
            "name": u.get("name") or u.get("first_name") or "",
            "email": u.get("email") or "",
            "attempts": t["attempts"],
            "answered": t["answered"],
            "accuracy_pct": round(t["correct"] / t["answered"] * 100, 1) if t["answered"] else None,
            "weakest_category": weakest.get(uid),
            "exam": exam_avg.get(uid),
            "current_streak": u.get("current_streak", 0),
            "last_activity": t.get("last_activity"),
            "days_inactive": days,
            "inactive": days is not None and days >= inactive_days,
        })
    return {"inactive_days": inactive_days, "count": len(items), "items": items}


async def student_memory(db, user_id: str) -> Optional[dict]:
    """What Michael AI knows about one student (same source the chat prompt uses)."""
    user = await db.users.find_one(
        {"id": user_id},
        {"_id": 0, "id": 1, "email": 1, "name": 1, "first_name": 1, "device_id": 1,
         "current_streak": 1, "best_streak": 1},
    )
    if not user:
        return None

    from teacher_chat import fetch_student_learning_memory  # lazy: heavy module

    memory = await fetch_student_learning_memory(user.get("device_id"), user_id, "no")
    active, mastered = (
        await db.user_mistakes.count_documents({"user_id": user_id, "active": True}),
        await db.user_mistakes.count_documents({"user_id": user_id, "mastered": True}),
    )
    recent_mistakes = []
    async for m in db.user_mistakes.find(
        {"user_id": user_id, "active": True}, {"_id": 0}
    ).limit(10):
        recent_mistakes.append({k: v for k, v in m.items() if k != "user_id"})

    return {
        "user": {"id": user["id"], "name": user.get("name") or user.get("first_name") or "",
                 "email": user.get("email") or ""},
        "memory": memory,
        "active_mistakes": active,
        "mastered_mistakes": mastered,
        "recent_active_mistakes": recent_mistakes,
    }
