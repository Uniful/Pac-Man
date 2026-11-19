# src/highscores.py

import json


def load_highscores(filename: str = "highscores.json") -> list[dict]:
    """Return the 10 highest scores, sorted from highest to lowest."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            scores = json.load(file)
    except (OSError, json.JSONDecodeError):
        return []

    if not isinstance(scores, list):
        return []

    valid_scores = []
    for entry in scores:
        if not isinstance(entry, dict):
            continue
        name = entry.get("name")
        score = entry.get("score")
        if (
            isinstance(name, str)
            and 0 < len(name) <= 10
            and all(c.isalnum() or c == " " for c in name)
            and type(score) is int
            and score >= 0
        ):
            valid_scores.append({"name": name, "score": score})

    return sorted(
        valid_scores,
        key=lambda item: item["score"],
        reverse=True,
    )[:10]