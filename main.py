"""
Task Manager REST API – Module 05
Run from the project root:
    uvicorn app.main:app --reload
"""
import os
import sqlite3
from pathlib import Path
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException, status
from pydantic import BaseModel, Field, ConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = Path(os.getenv("DATABASE_PATH", BASE_DIR / "tasks.db"))
API_KEY = os.getenv("TASK_API_KEY", "dev-secret-key-change-me")

app = FastAPI(
    title="Task Manager API",
    description="A learning project demonstrating FastAPI, SQLite CRUD, API-key authentication, and validation.",
    version="1.0.0",
)


def get_connection():
    """Open a SQLite connection and return rows as dictionaries."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    """Create the tasks table if it does not already exist."""
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL DEFAULT '',
                completed INTEGER NOT NULL DEFAULT 0
            )
            """
        )


@app.on_event("startup")
def startup_event():
    init_db()


class TaskCreate(BaseModel):
    """Input schema used when creating a task."""
    title: str = Field(min_length=1, max_length=100)
    description: str = Field(default="", max_length=500)
    completed: bool = False


class TaskUpdate(BaseModel):
    """Input schema used when updating a task."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    """Output schema returned by the API."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    completed: bool


def require_api_key(x_api_key: Optional[str] = Header(default=None)):
    """Reject requests that do not provide the configured API key."""
    if x_api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )


def row_to_task(row):
    """Convert a SQLite row into a JSON-friendly task dictionary."""
    return {
        "id": row["id"],
        "title": row["title"],
        "description": row["description"],
        "completed": bool(row["completed"]),
    }


@app.get("/")
def home():
    return {"message": "Task Manager API is running", "docs": "/docs"}


@app.post(
    "/tasks",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(require_api_key)],
)
def create_task(task: TaskCreate):
    with get_connection() as connection:
        cursor = connection.execute(
            "INSERT INTO tasks (title, description, completed) VALUES (?, ?, ?)",
            (task.title, task.description, int(task.completed)),
        )
        task_id = cursor.lastrowid
        row = connection.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    return row_to_task(row)


@app.get(
    "/tasks",
    response_model=list[TaskResponse],
    dependencies=[Depends(require_api_key)],
)
def list_tasks():
    with get_connection() as connection:
        rows = connection.execute("SELECT * FROM tasks ORDER BY id").fetchall()
    return [row_to_task(row) for row in rows]


@app.get(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    dependencies=[Depends(require_api_key)],
)
def get_task(task_id: int):
    with get_connection() as connection:
        row = connection.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return row_to_task(row)


@app.put(
    "/tasks/{task_id}",
    response_model=TaskResponse,
    dependencies=[Depends(require_api_key)],
)
def update_task(task_id: int, task: TaskUpdate):
    updates = task.model_dump(exclude_unset=True)
    if not updates:
        raise HTTPException(status_code=400, detail="Provide at least one field to update")

    with get_connection() as connection:
        existing = connection.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
        if existing is None:
            raise HTTPException(status_code=404, detail="Task not found")

        fields = []
        values = []
        for field, value in updates.items():
            fields.append(f"{field} = ?")
            values.append(int(value) if field == "completed" and value is not None else value)
        values.append(task_id)

        connection.execute(
            f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?",
            values,
        )
        updated = connection.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()

    return row_to_task(updated)


@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_200_OK,
    dependencies=[Depends(require_api_key)],
)
def delete_task(task_id: int):
    with get_connection() as connection:
        cursor = connection.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        if cursor.rowcount == 0:
            raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully", "task_id": task_id}
