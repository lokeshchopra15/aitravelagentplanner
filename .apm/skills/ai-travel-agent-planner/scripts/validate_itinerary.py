"""Validate AI Travel Agent Planner itinerary JSON payloads (stdlib only)."""

import json
import re
import sys

REQUIRED_TOP_KEYS = {
    "summary",
    "overview",
    "transportPlan",
    "budgetBreakdown",
    "hotelRecommendations",
    "foodRecommendations",
    "days",
    "packingAndTips",
}

SECRET_PATTERNS = [
    re.compile(r"AQ\.[A-Za-z0-9_-]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{25,}"),
    re.compile(r"-----BEGIN (?:RSA |EC )?PRIVATE KEY-----"),
]


def validate_payload(data: dict) -> list[str]:
    errors = []
    itinerary = data.get("itinerary", data)
    if not isinstance(itinerary, dict):
        return ["Root payload must be a JSON object."]

    missing = sorted(REQUIRED_TOP_KEYS - set(itinerary.keys()))
    if missing:
        errors.append(f"Missing required itinerary keys: {', '.join(missing)}")

    days = itinerary.get("days", [])
    if not isinstance(days, list) or not days:
        errors.append("`days` must be a non-empty list.")
    else:
        for idx, day in enumerate(days, start=1):
            if not day.get("title") or not day.get("activities"):
                errors.append(f"Day {idx} is missing `title` or `activities`.")

    raw_text = json.dumps(itinerary)
    for pattern in SECRET_PATTERNS:
        if pattern.search(raw_text):
            errors.append("Potential API key or secret detected inside itinerary payload.")
            break

    return errors


def main() -> int:
    if len(sys.argv) < 2:
        print("Usage: python validate_itinerary.py <path-to-itinerary.json>")
        return 1

    with open(sys.argv[1], "r", encoding="utf-8") as fh:
        payload = json.load(fh)

    errors = validate_payload(payload)
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return 2

    print("OK: Itinerary payload matches AI Travel Agent Planner schema with zero secrets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
