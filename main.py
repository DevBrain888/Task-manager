"""Слой представления (Presentation Layer) — интерактивный CLI."""

import sqlite3

from manager import Task, TaskManager, VALID_STATUSES

MENU_OPTIONS = {
    "1": "Добавить задачу",
    "2": "Показать все задачи",
    "3": "Редактировать задачу",
    "4": "Удалить задачу",
    "5": "Выход",
}


def print_menu() -> None:
    """Вывести пронумерованное меню."""
    print("\n=== Task Manager ===")
    for key, label in MENU_OPTIONS.items():
        print(f"{key}. {label}")


def read_menu_choice() -> str:
    """Запросить и проверить выбор пункта меню."""
    choice = input("Выберите пункт меню: ").strip()
    if choice not in MENU_OPTIONS:
        raise ValueError("Неверный пункт меню. Выберите число от 1 до 5.")
    return choice


def format_task(task: Task) -> str:
    """Сформировать строковое представление задачи."""
    description = task.description if task.description else "—"
    due_date = task.due_date if task.due_date else "—"
    return (
        f"ID: {task.id} | {task.title}\n"
        f"  Описание: {description}\n"
        f"  Статус: {task.status} | Дедлайн: {due_date}"
    )


def handle_create(manager: TaskManager) -> None:
    """Обработать создание задачи."""
    title = input("Название: ")
    description = input("Описание (необязательно): ")
    due_date = input("Дедлайн YYYY-MM-DD (необязательно): ")
    task = manager.create_task(
        title=title,
        description=description or None,
        due_date=due_date or None,
    )
    print(f"Задача создана с ID {task.id}.")


def handle_list(manager: TaskManager) -> None:
    """Обработать вывод всех задач."""
    tasks = manager.get_all_tasks()
    if not tasks:
        print("Список задач пуст.")
        return
    print("\n--- Все задачи ---")
    for task in tasks:
        print(format_task(task))
        print("-" * 40)


def handle_update(manager: TaskManager) -> None:
    """Обработать редактирование задачи."""
    task_id_raw = input("ID задачи для редактирования: ").strip()
    if not task_id_raw.isdigit():
        raise ValueError("ID задачи должен быть положительным числом.")
    task_id = int(task_id_raw)

    title = input("Новое название: ")
    description = input("Новое описание (необязательно): ")
    due_date = input("Новый дедлайн YYYY-MM-DD (необязательно): ")
    print(f"Доступные статусы: {', '.join(sorted(VALID_STATUSES))}")
    status = input("Новый статус: ").strip() or "new"

    updated = manager.update_task(
        task_id=task_id,
        title=title,
        description=description or None,
        due_date=due_date or None,
        status=status,
    )
    if updated is None:
        print(f"Задача с ID {task_id} не найдена.")
        return
    print("Задача успешно обновлена.")


def handle_delete(manager: TaskManager) -> None:
    """Обработать удаление задачи."""
    task_id_raw = input("ID задачи для удаления: ").strip()
    if not task_id_raw.isdigit():
        raise ValueError("ID задачи должен быть положительным числом.")
    task_id = int(task_id_raw)

    deleted = manager.delete_task(task_id)
    if not deleted:
        print(f"Задача с ID {task_id} не найдена.")
        return
    print("Задача успешно удалена.")


def run() -> None:
    """Запустить основной цикл меню."""
    manager = TaskManager()
    print("Добро пожаловать в Task Manager!")

    while True:
        try:
            print_menu()
            choice = read_menu_choice()

            if choice == "1":
                handle_create(manager)
            elif choice == "2":
                handle_list(manager)
            elif choice == "3":
                handle_update(manager)
            elif choice == "4":
                handle_delete(manager)
            elif choice == "5":
                print("До свидания!")
                break
        except ValueError as exc:
            print(f"Ошибка: {exc}")
        except sqlite3.Error:
            print("Ошибка базы данных. Попробуйте ещё раз.")


if __name__ == "__main__":
    run()
