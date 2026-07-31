import sqlite3
import os
from datetime import datetime

from fastapi import FastAPI, HTTPException, Header, Depends
from pydantic import BaseModel
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("API_KEY")

if API_KEY is None:
    raise RuntimeError("API_KEY is missing from environment variables")


DATABASE = "tasks.db"


class TaskCreate(BaseModel):
    title: str
    done: bool = False


app = FastAPI()


def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def verify_api_key(x_api_key: str = Header()):
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API Key"
        )


@app.get("/api/v1/tasks")
def get_tasks():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    conn.close()

    return [dict(task) for task in tasks]


@app.get("/api/v1/tasks/{task_id}")
def get_task(task_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    )

    task = cursor.fetchone()

    conn.close()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return dict(task)


@app.post("/api/v1/tasks", status_code=201)
def create_task(
    task: TaskCreate,
    _: None = Depends(verify_api_key)
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO tasks(title, done, created_at)
        VALUES (?, ?, ?)
        """,
        (
            task.title,
            task.done,
            datetime.now().isoformat()
        )
    )

    conn.commit()

    task_id = cursor.lastrowid

    conn.close()

    return {
        "id": task_id,
        "title": task.title,
        "done": task.done
    }


@app.put("/api/v1/tasks/{task_id}")
def update_task(
    task_id: int,
    task: TaskCreate,
    _: None = Depends(verify_api_key)
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    )

    existing_task = cursor.fetchone()

    if existing_task is None:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    cursor.execute(
        """
        UPDATE tasks
        SET title=?, done=?
        WHERE id=?
        """,
        (
            task.title,
            task.done,
            task_id
        )
    )

    conn.commit()

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    )

    updated_task = cursor.fetchone()

    conn.close()

    return dict(updated_task)


@app.delete("/api/v1/tasks/{task_id}", status_code=204)
def delete_task(
    task_id: int,
    _: None = Depends(verify_api_key)
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE id=?",
        (task_id,)
    )

    task = cursor.fetchone()

    if task is None:
        conn.close()
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    cursor.execute(
        "DELETE FROM tasks WHERE id=?",
        (task_id,)
    )

    conn.commit()

    conn.close()

    return