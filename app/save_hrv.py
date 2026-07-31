from app.parsers.hrv import parse_hrv
from app.utils.files import iter_files
from app.database_utils import upsert_daily_summary


def save_hrv():
    for hrv_file in iter_files("data/raw/hrv"):
        print(f"Using {hrv_file}")

        data = parse_hrv(hrv_file)
        if data is None:
            print("  HRV unavailable; skipped.")
            continue

        upsert_daily_summary(
            {
                "date": data["date"],
                "hrv_last_night_avg": data["last_night_avg"],
                "hrv_weekly_avg": data["weekly_avg"],
                "hrv_last_night_high": data["last_night_high"],
                "hrv_status": data["status"],
                "hrv_baseline_low": data["baseline_low"],
                "hrv_baseline_high": data["baseline_high"],
            }
        )

    print("HRV saved.")


if __name__ == "__main__":
    save_hrv()
