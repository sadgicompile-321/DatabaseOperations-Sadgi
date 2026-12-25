import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name, age, course) VALUES (%s, %s, %s)",
        ("Rahul", 20, "Python")
    )

    conn.commit()

    print("Record inserted successfully!")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)