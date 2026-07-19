import json
import pickle
from pathlib import Path
from datetime import date

SESSION_FILE = Path("config/garmin_session.pkl")
OUTPUT_DIR = Path("data/raw")


def collect():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    today = date.today().isoformat()

    with open(SESSION_FILE, "rb") as f:
        api = pickle.load(f)

    sources = {
        "sleep": lambda: api.get_sleep_data(today),
        "hrv": lambda: api.get_hrv_data(today),
        "body_battery": lambda: api.get_body_battery(today),
        "stress": lambda: api.get_stress_data(today),
        "summary": lambda: api.get_user_summary(today),
        "activity": lambda: api.get_last_activity(),
    }

    for name, func in sources.items():
        print(f"Collecting {name}...")

        try:
            data = func()

            folder = OUTPUT_DIR / name
            folder.mkdir(parents=True, exist_ok=True)

            filename = folder / f"{today}.json"

            with open(filename, "w", encoding="utf8") as f:
                json.dump(data, f, indent=2, ensure_ascii=False)

            print(f"  ✓ saved {filename}")

        except Exception as e:
            print(f"  ✗ {e}")

    print("\nDone.")


if __name__ == "__main__":
    collect()
