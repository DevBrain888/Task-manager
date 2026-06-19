"""Модульные тесты для TaskManager."""

import unittest
import uuid

from manager import TaskManager


class TestTaskManager(unittest.TestCase):
    """Тесты бизнес-логики TaskManager с изолированной in-memory БД."""

    def setUp(self) -> None:
        """Инициализировать чистую базу данных в оперативной памяти."""
        db_uri = f"file:test_{uuid.uuid4().hex}?mode=memory&cache=shared"
        self.manager = TaskManager(db_path=db_uri)

    def test_create_task_returns_id(self) -> None:
        """Успешное создание задачи с возвратом ID."""
        task = self.manager.create_task(
            title="Купить молоко",
            description="2 литра",
            due_date="2026-06-30",
        )
        self.assertIsNotNone(task.id)
        self.assertGreater(task.id, 0)
        self.assertEqual(task.title, "Купить молоко")
        self.assertEqual(task.status, "new")

    def test_create_task_strips_title(self) -> None:
        """Название обрезается от пробелов по краям."""
        task = self.manager.create_task(title="  Задача  ")
        self.assertEqual(task.title, "Задача")

    def test_empty_title_raises_value_error(self) -> None:
        """Пустое название вызывает ValueError."""
        with self.assertRaises(ValueError):
            self.manager.create_task(title="")

    def test_whitespace_title_raises_value_error(self) -> None:
        """Название из одних пробелов вызывает ValueError."""
        with self.assertRaises(ValueError):
            self.manager.create_task(title="   ")

    def test_invalid_due_date_raises_value_error(self) -> None:
        """Некорректный формат даты вызывает ValueError."""
        with self.assertRaises(ValueError):
            self.manager.create_task(title="Задача", due_date="31-06-2026")

    def test_update_task_status(self) -> None:
        """Изменение статуса задачи."""
        task = self.manager.create_task(title="Проект")
        updated = self.manager.update_task(
            task_id=task.id,
            title="Проект",
            status="in_progress",
        )
        self.assertIsNotNone(updated)
        self.assertEqual(updated.status, "in_progress")

    def test_delete_task(self) -> None:
        """Удаление задачи."""
        task = self.manager.create_task(title="Временная задача")
        deleted = self.manager.delete_task(task.id)
        self.assertTrue(deleted)
        self.assertEqual(self.manager.get_all_tasks(), [])

    def test_get_all_tasks_empty(self) -> None:
        """Получение пустого списка задач."""
        self.assertEqual(self.manager.get_all_tasks(), [])

    def test_get_all_tasks_with_items(self) -> None:
        """Получение заполненного списка задач."""
        self.manager.create_task(title="Первая")
        self.manager.create_task(title="Вторая")
        tasks = self.manager.get_all_tasks()
        self.assertEqual(len(tasks), 2)
        self.assertEqual(tasks[0].title, "Первая")
        self.assertEqual(tasks[1].title, "Вторая")

    def test_update_nonexistent_task_returns_none(self) -> None:
        """Обновление несуществующей задачи возвращает None."""
        result = self.manager.update_task(
            task_id=999,
            title="Не существует",
            status="done",
        )
        self.assertIsNone(result)

    def test_delete_nonexistent_task_returns_false(self) -> None:
        """Удаление несуществующей задачи возвращает False."""
        self.assertFalse(self.manager.delete_task(999))

    def test_invalid_status_raises_value_error(self) -> None:
        """Недопустимый статус вызывает ValueError."""
        with self.assertRaises(ValueError):
            self.manager.create_task(title="Задача", status="archived")


if __name__ == "__main__":
    unittest.main()
