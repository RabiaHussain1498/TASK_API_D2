import sqlite3

conn = sqlite3.connect("tasks_backup.db")
cursor = conn.cursor()

title = input("Enter task title: ")

query = f"SELECT * FROM tasks WHERE title='{title}'"

print("\nGenerated SQL query:")
print(query)

cursor.executescript(query)

conn.close()