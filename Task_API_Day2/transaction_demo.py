import sqlite3


DATABASE = "tasks.db"


conn = sqlite3.connect(DATABASE)

cursor = conn.cursor()


# Create audit table
cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS task_audit_log(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER,
        action TEXT,
        created_at TEXT
    )
    """
)

conn.commit()


try:
    # Start transaction
    conn.execute("BEGIN")

    # 1. Mark task as done
    cursor.execute(
        """
        UPDATE tasks
        SET done=1
        WHERE id=1
        """
    )

    print("Task updated")


    # DELIBERATE FAILURE
    raise Exception("Something failed before audit log")


    # 2. Insert audit log
    cursor.execute(
        """
        INSERT INTO task_audit_log
        (task_id, action, created_at)
        VALUES (?, ?, ?)
        """,
        (
            1,
            "Marked task as done",
            "2026-07-31"
        )
    )


    conn.commit()


except Exception as e:

    print("Error:", e)

    # Undo everything
    conn.rollback()


# Check task
cursor.execute(
    "SELECT * FROM tasks WHERE id=1"
)

print("\nTask after transaction:")
print(cursor.fetchone())


# Check audit log
cursor.execute(
    "SELECT * FROM task_audit_log"
)

print("\nAudit log:")
print(cursor.fetchall())


conn.close()