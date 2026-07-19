from app.database import get_connection


def upsert_daily_summary(data: dict):
    data = data.copy()

    date = data.pop("date")

    columns = list(data.keys())

    insert_columns = ["date"] + columns

    placeholders = ", ".join(["%s"] * len(insert_columns))

    updates = ", ".join(
        f"{col}=EXCLUDED.{col}" for col in columns
    )

    sql = f"""
        INSERT INTO daily_summary
        ({', '.join(insert_columns)})
        VALUES ({placeholders})

        ON CONFLICT (date)
        DO UPDATE SET
        {updates}
    """

    values = [date] + [data[c] for c in columns]

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(sql, values)

    conn.commit()

    cur.close()
    conn.close()
