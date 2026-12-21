from math import isfinite


def plan(rows, slots):
    if type(slots) is not int or slots < 0:
        raise ValueError("invalid review budget")
    result = {"review": [], "defer": [], "draft": []}
    seen = set()
    for key, score in rows:
        if key in seen or not isfinite(score) or not 0 <= score <= 1:
            raise ValueError("duplicate key or invalid score")
        seen.add(key)
        lane = "draft" if score >= 0.8 else "review"
        if lane == "review" and len(result["review"]) >= slots:
            lane = "defer"
        result[lane].append(key)
    return result
