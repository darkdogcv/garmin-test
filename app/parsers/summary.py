import json


def parse_summary(filename):
    with open(filename, "r") as f:
        data = json.load(f)

    if not data.get("includesWellnessData"):
        return None

    return {
        "date": data["calendarDate"],
        "total_steps": data["totalSteps"],
        "total_distance_m": data["totalDistanceMeters"],
        "total_kcal": int(data["totalKilocalories"]),
        "active_kcal": int(data["activeKilocalories"]),
        "active_seconds": data["activeSeconds"],
        "highly_active_seconds": data["highlyActiveSeconds"],
        "moderate_minutes": data["moderateIntensityMinutes"],
        "vigorous_minutes": data["vigorousIntensityMinutes"],
        "min_hr": data["minHeartRate"],
        "max_hr": data["maxHeartRate"],
        "resting_hr": data["restingHeartRate"],
        "avg_stress": data["averageStressLevel"],
        "max_stress": data["maxStressLevel"],
        "stress_qualifier": data["stressQualifier"],
        "bb_high": data["bodyBatteryHighestValue"],
        "bb_low": data["bodyBatteryLowestValue"],
        "bb_wake": data["bodyBatteryAtWakeTime"],
        "bb_sleep": data["bodyBatteryDuringSleep"],
        "bb_current": data["bodyBatteryMostRecentValue"],
    }
