import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id SERIAL PRIMARY KEY,
        name VARCHAR(50),
        age INT,
        course VARCHAR(50)
    );
    """)

    conn.commit()

    print("✅ Table created successfully!")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)