import json


def parse_hrv(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    hrv = data.get("hrvSummary")
    if hrv is None:
        return None

    baseline = hrv["baseline"]

    return {
        "date": hrv["calendarDate"],
        "last_night_avg": hrv["lastNightAvg"],
        "weekly_avg": hrv["weeklyAvg"],
        "last_night_high": hrv["lastNight5MinHigh"],
        "status": hrv["status"],
        "baseline_low": baseline["balancedLow"],
        "baseline_high": baseline["balancedUpper"],
    }


if __name__ == "__main__":
    from pathlib import Path

    result = parse_hrv(
        Path("data/raw/hrv/2026-07-19.json")
    )

    print(result)
