import json
from pathlib import Path


def parse_sleep(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    sleep = data["dailySleepDTO"]

    return {
        "date": sleep.get("calendarDate"),
        "duration": sleep.get("sleepTimeSeconds"),
        "deep_sleep": sleep.get("deepSleepSeconds"),
        "light_sleep": sleep.get("lightSleepSeconds"),
        "rem_sleep": sleep.get("remSleepSeconds"),
        "awake": sleep.get("awakeSleepSeconds"),
        "resting_hr": data.get("restingHeartRate"),
        "body_battery_change": data.get("bodyBatteryChange"),
        "avg_hrv": data.get("avgOvernightHrv"),
    }


if __name__ == "__main__":
    result = parse_sleep(
        Path("data/raw/sleep/2026-07-19.json")
    )

    print(result)
