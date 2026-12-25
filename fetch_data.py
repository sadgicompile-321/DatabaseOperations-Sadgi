import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    cur.execute("SELECT * FROM students")

    record = cur.fetchone()

    print("Fetched Record:")
    print(record)

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)