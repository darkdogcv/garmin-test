from app.parsers.summary import parse_summary
from app.utils.files import iter_files
from app.database_utils import upsert_daily_summary


def save_summary():
    for summary_file in iter_files("data/raw/summary"):
        print(f"Using {summary_file}")

        data = parse_summary(summary_file)
        if data is None:
            print("  Summary unavailable; skipped.")
            continue

        upsert_daily_summary(data)

    print("Summary saved.")


if __name__ == "__main__":
    save_summary()
