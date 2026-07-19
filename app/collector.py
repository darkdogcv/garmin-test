import pickle
from pathlib import Path
from datetime import date

from app.sources import SOURCES
from app.collector_core import collect_one

SESSION_FILE = Path("config/garmin_session.pkl")


def load_api():
    with open(SESSION_FILE, "rb") as f:
        return pickle.load(f)


def collect():
    api = load_api()

    today = date.today().isoformat()

    for source_name, method_name in SOURCES.items():
        print(f"Collecting {source_name}...")

        try:
            filename = collect_one(
                api=api,
                source_name=source_name,
                method_name=method_name,
                day=today,
            )

            print(f"  ✓ saved {filename}")

        except Exception as e:
            print(f"  ✗ {e}")

    print("\nDone.")


if __name__ == "__main__":
    collect()
