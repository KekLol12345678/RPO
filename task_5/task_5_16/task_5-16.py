import psycopg2

try:
    connection = psycopg2.connect(
        host="localhost",
        port="5435",
        user="postgres",
        password="student",
        database="student_task"
    )
    cursor = connection.cursor()

    cursor.execute("SELECT id, name, category FROM products LIMIT 10;")
    rows = cursor.fetchall()

    for row in rows:
        print(f"Товар: {row[0]} | {row[1]} | {row[2]}")

    cursor.close()
    connection.close()

except Exception as error:
    print(f"Ошибка: {error}")
