from app.database import get_connection
from app.parsers.sleep import parse_sleep
from app.utils.files import latest_file


def save_sleep():
    sleep_file = latest_file("data/raw/sleep")

    print(f"Using {sleep_file}")

    data = parse_sleep(sleep_file)

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO daily_summary
        (
            date,
            sleep_duration,
            deep_sleep,
            light_sleep,
            rem_sleep,
            awake,
            resting_hr,
            body_battery_change,
            avg_hrv
        )
        VALUES
        (%s,%s,%s,%s,%s,%s,%s,%s,%s)

        ON CONFLICT (date)

        DO UPDATE SET
            sleep_duration = EXCLUDED.sleep_duration,
            deep_sleep = EXCLUDED.deep_sleep,
            light_sleep = EXCLUDED.light_sleep,
            rem_sleep = EXCLUDED.rem_sleep,
            awake = EXCLUDED.awake,
            resting_hr = EXCLUDED.resting_hr,
            body_battery_change = EXCLUDED.body_battery_change,
            avg_hrv = EXCLUDED.avg_hrv
        """,
        (
            data["date"],
            data["duration"],
            data["deep_sleep"],
            data["light_sleep"],
            data["rem_sleep"],
            data["awake"],
            data["resting_hr"],
            data["body_battery_change"],
            data["avg_hrv"],
        ),
    )

    conn.commit()

    cur.close()
    conn.close()

    print("Sleep saved.")


if __name__ == "__main__":
    save_sleep()
