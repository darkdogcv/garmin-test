from app.database import get_connection
from app.analytics.scoring import (
    sleep_score,
    hrv_score,
    activity_score,
    stress_score,
    recovery_score,
)


def calculate_daily_metrics(date):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM daily_summary WHERE date = %s",
        (date,)
    )

    row = cur.fetchone()

    if row is None:
        raise ValueError(f"No daily_summary for {date}")

    columns = [desc[0] for desc in cur.description]
    summary = dict(zip(columns, row))

    scores = {
        "sleep_score": sleep_score(summary),
        "hrv_score": hrv_score(summary),
        "activity_score": activity_score(summary),
        "stress_score": stress_score(summary),
    }

    scores["recovery_score"] = recovery_score(scores)

    print("\nCalculated metrics:\n")

    for key, value in scores.items():
        print(f"{key:20} {value}")

    cur.close()
    conn.close()


if __name__ == "__main__":
    calculate_daily_metrics("2026-07-19")
