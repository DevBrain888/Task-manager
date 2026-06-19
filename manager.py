"""Слой бизнес-логики (Business Logic / Service Layer)."""

import sqlite3
from datetime import datetime
from typing import Optional

import database

MEMORY_DB_URI = "file:task_manager_mem?mode=memory&cache=shared"

VALID_STATUSES = frozenset({"new", "in_progress", "done"})
DATE_FORMAT = "%Y-%m-%d"


class Task:
    """DTO-сущность, инкапсулирующая атрибуты задачи."""

    def __init__(
        self,
        task_id: int,
        title: str,
        description: Optional[str],
        status: str,
        due_date: Optional[str],
    ) -> None:
        self.id = task_id
        self.title = title
        self.description = description
        self.status = status
        self.due_date = due_date

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """Создать Task из словаря, полученного из БД."""
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data["description"],
            status=data["status"],
            due_date=data["due_date"],
        )


class TaskManager:
    """Координирует бизнес-операции над задачами."""

    def __init__(self, db_path: str = database.DEFAULT_DB_PATH) -> None:
        self._keeper_conn: Optional[sqlite3.Connection] = None
        self.db_path = db_path
        if db_path == ":memory:":
            self.db_path = MEMORY_DB_URI
        if self._is_shared_memory(self.db_path):
            self._keeper_conn = sqlite3.connect(self.db_path, uri=True)
        database.init_db(self.db_path)

    @staticmethod
    def _is_shared_memory(db_path: str) -> bool:
        """Проверить, используется ли shared in-memory URI."""
        return db_path.startswith("file:") and "mode=memory" in db_path

    def _validate_title(self, title: str) -> str:
        """Проверить и нормализовать название задачи."""
        normalized = title.strip()
        if not normalized:
            raise ValueError("Название задачи не может быть пустым.")
        return normalized

    def _validate_due_date(self, due_date: Optional[str]) -> Optional[str]:
        """Проверить формат даты дедлайна (YYYY-MM-DD)."""
        if due_date is None or due_date.strip() == "":
            return None
        datetime.strptime(due_date.strip(), DATE_FORMAT)
        return due_date.strip()

    def _validate_status(self, status: str) -> str:
        """Проверить допустимость статуса задачи."""
        if status not in VALID_STATUSES:
            raise ValueError(
                f"Недопустимый статус. Допустимые значения: {', '.join(sorted(VALID_STATUSES))}."
            )
        return status

    def create_task(
        self,
        title: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
        status: str = "new",
    ) -> Task:
        """Создать новую задачу и вернуть её."""
        validated_title = self._validate_title(title)
        validated_due_date = self._validate_due_date(due_date)
        validated_status = self._validate_status(status)
        normalized_description = description.strip() if description else None
        if normalized_description == "":
            normalized_description = None

        task_id = database.insert_task(
            title=validated_title,
            description=normalized_description,
            status=validated_status,
            due_date=validated_due_date,
            db_path=self.db_path,
        )
        return Task(
            task_id=task_id,
            title=validated_title,
            description=normalized_description,
            status=validated_status,
            due_date=validated_due_date,
        )

    def get_all_tasks(self) -> list[Task]:
        """Получить список всех задач."""
        rows = database.fetch_all_tasks(db_path=self.db_path)
        return [Task.from_dict(row) for row in rows]

    def update_task(
        self,
        task_id: int,
        title: str,
        description: Optional[str] = None,
        due_date: Optional[str] = None,
        status: str = "new",
    ) -> Optional[Task]:
        """Обновить задачу. Вернуть Task или None, если задача не найдена."""
        validated_title = self._validate_title(title)
        validated_due_date = self._validate_due_date(due_date)
        validated_status = self._validate_status(status)
        normalized_description = description.strip() if description else None
        if normalized_description == "":
            normalized_description = None

        updated = database.update_task_by_id(
            task_id=task_id,
            title=validated_title,
            description=normalized_description,
            status=validated_status,
            due_date=validated_due_date,
            db_path=self.db_path,
        )
        if not updated:
            return None

        return Task(
            task_id=task_id,
            title=validated_title,
            description=normalized_description,
            status=validated_status,
            due_date=validated_due_date,
        )

    def delete_task(self, task_id: int) -> bool:
        """Удалить задачу. Вернуть True, если задача была удалена."""
        return database.delete_task_by_id(task_id, db_path=self.db_path)
