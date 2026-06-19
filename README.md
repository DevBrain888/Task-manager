<p align="center">
  <img src="image.png" alt="Task Manager — скриншот CLI" width="700">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python_3.10%2B-blue" alt="Python Version">
  <img src="https://img.shields.io/badge/version-v_0.1.0-violet" alt="Task Manager Version">
  <img src="https://img.shields.io/badge/stdlib_only-2b9348" alt="Stdlib Only">
  <img src="https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white" alt="SQLite">
</p>

## About

📋 **Task Manager** — консольное MVP-приложение для управления задачами (Todo List).

Программа позволяет создавать, просматривать, редактировать и удалять задачи с названием, описанием, статусом и дедлайном. Данные хранятся локально в SQLite — без внешних зависимостей, только стандартная библиотека Python.

**Архитектура проекта:**

| Файл | Слой | Назначение |
|------|------|------------|
| `database.py` | Persistence | Работа с SQLite, параметризованные запросы |
| `manager.py` | Business Logic | Классы `Task` и `TaskManager`, валидация |
| `main.py` | Presentation | Интерактивное CLI-меню |
| `test_manager.py` | Tests | Модульные тесты на `unittest` |

## Documentation

### Local launch (for development)

**Вариант A — Только Python (минимальный запуск):**

Подходит, если на компьютере установлен только Python 3.10+.

1. Скачайте или клонируйте проект и перейдите в папку:
   ```bash
   cd task_manager
   ```
2. Проверьте версию Python:
   ```bash
   python --version
   ```
   На Linux/macOS команда может называться `python3`.
3. Запуск:
   ```bash
   python main.py
   ```
   После старта откроется интерактивное меню в терминале.

**Вариант B — С uv (рекомендуется для разработки):**

1. Перейдите в папку проекта:
   ```bash
   cd task_manager
   ```
2. Запуск через uv (виртуальное окружение создаётся автоматически):
   ```bash
   uv run main.py
   ```
3. Запуск тестов:
   ```bash
   uv run python -m unittest test_manager.py -v
   ```

**Вариант C — Классическое виртуальное окружение:**

1. Создать и активировать venv:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\Activate.ps1
   # Linux/macOS
   source .venv/bin/activate
   ```
2. Запуск:
   ```bash
   python main.py
   ```
3. Тесты:
   ```bash
   python -m unittest test_manager.py -v
   ```

---

### Меню приложения

| Пункт | Действие |
|-------|----------|
| 1 | Добавить задачу |
| 2 | Показать все задачи |
| 3 | Редактировать задачу |
| 4 | Удалить задачу |
| 5 | Выход |

**Форматы данных:**

- Дедлайн: `YYYY-MM-DD` (например, `2026-06-20`)
- Статусы: `new`, `in_progress`, `done`

Файл базы данных `tasks.db` создаётся автоматически в текущей папке при первом запуске.

---

## 🚀 Distribute

### 📦 Минимальные требования

- Python 3.10+
- Терминал (Command Prompt, PowerShell, bash и т.д.)
- (Опционально) [uv](https://docs.astral.sh/uv/) — для удобной разработки
- (Опционально) git — для клонирования репозитория

Внешние Python-пакеты для работы приложения **не требуются** — используются только модули стандартной библиотеки (`sqlite3`, `datetime`, `unittest`).

### 🔧 Troubleshooting

- **`python` не найден** — попробуйте `python3` или установите Python с [python.org](https://www.python.org/downloads/).
- **Ошибка формата даты** — дедлайн должен быть строго в формате `YYYY-MM-DD`, например `2029-09-09`.
- **Пустое название задачи** — поле «Название» обязательно; пробелы по краям обрезаются автоматически.
- **Недопустимый статус** — используйте только `new`, `in_progress` или `done`.
- **Задача не найдена** — проверьте ID через пункт меню «Показать все задачи».
- **Проблемы с `tasks.db`** — убедитесь, что у программы есть права на запись в папку проекта.

## License

Проект распространяется без явной лицензии. При публикации на GitHub рекомендуется добавить файл `LICENSE`.
