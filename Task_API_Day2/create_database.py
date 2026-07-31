import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    done BOOLEAN NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL
)
""")

cursor.execute(
    "INSERT INTO tasks(title, done, created_at) VALUES (?, ?, ?)",
    ("Study Python", 0, "2026-07-31")
)

cursor.execute(
    "INSERT INTO tasks(title, done, created_at) VALUES (?, ?, ?)",
    ("Learn SQL", 0, "2026-07-31")
)

cursor.execute(
    "INSERT INTO tasks(title, done, created_at) VALUES (?, ?, ?)",
    ("Read AI Paper", 1, "2026-07-31")
)

conn.commit()
conn.close()

print("Database created successfully")