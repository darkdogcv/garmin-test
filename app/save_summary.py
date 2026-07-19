from app.parsers.summary import parse_summary
from app.utils.files import latest_file
from app.database_utils import upsert_daily_summary


def save_summary():
    summary_file = latest_file("data/raw/summary")

    print(f"Using {summary_file}")

    data = parse_summary(summary_file)

    upsert_daily_summary(data)

    print("Summary saved.")


if __name__ == "__main__":
    save_summary()
