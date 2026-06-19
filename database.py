"""Слой доступа к данным (Persistence Layer) для SQLite."""

import sqlite3
from contextlib import contextmanager
from typing import Any, Generator, Optional

DEFAULT_DB_PATH = "tasks.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    status TEXT NOT NULL DEFAULT 'new',
    due_date TEXT
);
"""


def init_db(db_path: str = DEFAULT_DB_PATH) -> None:
    """Инициализировать БД и создать таблицу tasks, если её нет."""
    with get_connection(db_path) as conn:
        conn.execute(CREATE_TABLE_SQL)


@contextmanager
def get_connection(db_path: str = DEFAULT_DB_PATH) -> Generator[sqlite3.Connection, None, None]:
    """Вернуть контекстный менеджер соединения с автоматическим commit/rollback."""
    uri_mode = db_path.startswith("file:")
    conn = sqlite3.connect(db_path, uri=uri_mode)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except sqlite3.Error:
        conn.rollback()
        raise
    finally:
        conn.close()


def insert_task(
    title: str,
    description: Optional[str] = None,
    status: str = "new",
    due_date: Optional[str] = None,
    db_path: str = DEFAULT_DB_PATH,
) -> int:
    """Добавить задачу и вернуть её ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO tasks (title, description, status, due_date)
            VALUES (?, ?, ?, ?)
            """,
            (title, description, status, due_date),
        )
        return cursor.lastrowid


def fetch_all_tasks(db_path: str = DEFAULT_DB_PATH) -> list[dict[str, Any]]:
    """Получить все задачи, отсортированные по ID."""
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            "SELECT id, title, description, status, due_date FROM tasks ORDER BY id"
        )
        return [dict(row) for row in cursor.fetchall()]


def update_task_by_id(
    task_id: int,
    title: str,
    description: Optional[str],
    status: str,
    due_date: Optional[str],
    db_path: str = DEFAULT_DB_PATH,
) -> bool:
    """Обновить задачу по ID. Вернуть True, если запись найдена."""
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            UPDATE tasks
            SET title = ?, description = ?, status = ?, due_date = ?
            WHERE id = ?
            """,
            (title, description, status, due_date, task_id),
        )
        return cursor.rowcount > 0


def delete_task_by_id(task_id: int, db_path: str = DEFAULT_DB_PATH) -> bool:
    """Удалить задачу по ID. Вернуть True, если запись найдена."""
    with get_connection(db_path) as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cursor.rowcount > 0
