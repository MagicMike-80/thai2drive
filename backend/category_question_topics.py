"""Exact quiz topic aliases. No inference from broad legacy categories."""

TOPIC_ALIASES = {
    "right_of_way": ("right_of_way",),
    "positioning_lane": ("positioning_lane", "lane_positioning"),
    "interaction": ("interaction",),
    "speed_distance": ("speed_distance",),
    "road_conditions": ("road_conditions",),
    "signs_markings": ("signs_markings", "traffic_signs"),
}


def topic_filter(topic: str) -> dict:
    return {"learning_area_id": {"$in": list(TOPIC_ALIASES[topic])}}


async def topic_availability(collection, eligibility: dict) -> dict:
    """Read counts from the same image-ready pool used by practice."""
    rows = await collection.aggregate([
        {"$match": dict(eligibility)},
        {"$group": {
            "_id": {"topic": "$learning_area_id", "category": "$category"},
            "count": {"$sum": 1},
        }},
    ]).to_list(None)
    topics = dict.fromkeys(TOPIC_ALIASES, 0)
    categories = {}
    aliases = {alias: topic for topic, values in TOPIC_ALIASES.items() for alias in values}
    for row in rows:
        identity = row.get("_id") or {}
        count = row["count"]
        topic = aliases.get(identity.get("topic"))
        if topic:
            topics[topic] += count
        category = identity.get("category")
        if isinstance(category, str) and category:
            categories[category] = categories.get(category, 0) + count
    return {"topics": topics, "categories": categories}
