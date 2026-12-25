import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    cur.execute("TRUNCATE TABLE students RESTART IDENTITY")

    conn.commit()

    print("Table truncated successfully!")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)