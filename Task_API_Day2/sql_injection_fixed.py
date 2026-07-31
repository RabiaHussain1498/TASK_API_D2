import sqlite3

conn = sqlite3.connect("tasks_backup.db")
cursor = conn.cursor()

title = input("Enter task title: ")

query = "SELECT * FROM tasks WHERE title=?"

print("\nSQL query:")
print(query)

cursor.execute(query, (title,))

rows = cursor.fetchall()

print("\nResult:")
print(rows)

conn.close()