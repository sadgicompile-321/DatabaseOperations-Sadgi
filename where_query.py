import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    course = input("Enter Course to Search: ")

    cur.execute(
        "SELECT * FROM students WHERE course = %s",
        (course,)
    )

    records = cur.fetchall()

    if records:
        print("Matching Records:")
        for row in records:
            print(row)
    else:
        print("No matching records found.")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)