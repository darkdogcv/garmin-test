import argparse
import pickle
from pathlib import Path
from datetime import date, timedelta

from app.sources import SOURCES
from app.collector_core import collect_one

SESSION_FILE = Path("config/garmin_session.pkl")


def load_api():
    with open(SESSION_FILE, "rb") as f:
        return pickle.load(f)


def collect(days: int = 1):
    api = load_api()

    for offset in range(days):
        day = (date.today() - timedelta(days=offset)).isoformat()

        print(f"\n=== {day} ===")

        for source_name, method_name in SOURCES.items():
            print(f"Collecting {source_name}...")

            try:
                filename = collect_one(
                    api=api,
                    source_name=source_name,
                    method_name=method_name,
                    day=day,
                )

                print(f"  ✓ saved {filename}")

            except Exception as e:
                print(f"  ✗ {e}")

    print("\nDone.")


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--days",
        type=int,
        default=1,
        help="Number of days to collect",
    )

    args = parser.parse_args()

    collect(days=args.days)


if __name__ == "__main__":
    main()
