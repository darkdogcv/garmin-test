from app.collector import collect
from app.database import get_connection
from app.decision.engine import evaluate
from app.explanation import build_morning_report
from app.ingest import main as ingest
from app.notifications import send_once_per_day


def get_latest_complete_summary():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM daily_summary
                WHERE sleep_duration IS NOT NULL
                  AND bb_wake IS NOT NULL
                  AND hrv_status IS NOT NULL
                  AND avg_stress IS NOT NULL
                ORDER BY date DESC
                LIMIT 1
            """)
            row = cur.fetchone()

            if row is None:
                return None

            columns = [d.name for d in cur.description]
            return dict(zip(columns, row))


def main():
    collect()
    ingest()

    data = get_latest_complete_summary()

    if data is None:
        print("No data.")
        return

    decision = evaluate(data)

    report = build_morning_report(decision)

    print(report)

    send_once_per_day(report, data["date"])


if __name__ == "__main__":
    main()
