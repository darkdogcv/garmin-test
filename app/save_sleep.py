from app.parsers.sleep import parse_sleep
from app.utils.files import iter_files
from app.database_utils import upsert_daily_summary


def save_sleep():
    for sleep_file in iter_files("data/raw/sleep"):
        print(f"Using {sleep_file}")

        data = parse_sleep(sleep_file)

        upsert_daily_summary(
            {
                "date": data["date"],
                "sleep_duration": data["duration"],
                "deep_sleep": data["deep_sleep"],
                "light_sleep": data["light_sleep"],
                "rem_sleep": data["rem_sleep"],
                "awake": data["awake"],
                "resting_hr": data["resting_hr"],
                "body_battery_change": data["body_battery_change"],
                "avg_hrv": data["avg_hrv"],
            }
        )

    print("Sleep saved.")


if __name__ == "__main__":
    save_sleep()
