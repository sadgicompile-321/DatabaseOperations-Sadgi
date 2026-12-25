import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        database="studentdb",
        user="postgres",
        password="998190"
    )

    cur = conn.cursor()

    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")

    cur.execute(
        "INSERT INTO students(name, age, course) VALUES (%s, %s, %s)",
        (name, age, course)
    )

    conn.commit()

    print("Student inserted successfully!")

    cur.close()
    conn.close()

except Exception as e:
    print("Error:", e)