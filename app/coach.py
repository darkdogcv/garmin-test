from app.database import get_connection
from app.analytics.scoring import calculate_score, recommendation


def get_latest_summary():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT *
                FROM daily_summary
                ORDER BY date DESC
                LIMIT 1
            """)
            row = cur.fetchone()

            if row is None:
                return None

            columns = [d.name for d in cur.description]
            return dict(zip(columns, row))


def main():
    data = get_latest_summary()

    if data is None:
        print("No data.")
        return

    score, reasons = calculate_score(data)

    print("=" * 50)
    print("Morning Coach")
    print("=" * 50)
    print(f"Date: {data['date']}")
    print(f"Recovery score: {score}/100")
    print(f"Recommendation: {recommendation(score)}")

    print("\nReasons:")
    for reason in reasons:
        print(f" - {reason}")


if __name__ == "__main__":
    main()
