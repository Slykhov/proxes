# LibraryManagement — Python

Учебная информационная система управления библиотекой на Python.

## Стек
- Python 3.12+
- FastAPI — HTTP API
- SQLAlchemy 2 — работа с БД
- SQLite — локальная база данных
- Pydantic — проверка входных данных

## Структура
- `app/models` — модели предметной области и ORM.
- `app/dal` — подключение к БД и операции доступа к данным.
- `app/bll` — бизнес-правила.
- `app/api` — HTTP-маршруты.
- `docs` — диаграммы и материалы отчета.
- `tests` — место для автоматических тестов.

## Запуск в Windows
Откройте терминал в папке проекта и выполните:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Если команда активации заблокирована PowerShell, используйте:
```powershell
.venv\Scripts\activate.bat
```

## Запуск в macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload
```

После запуска откройте:
- API: http://127.0.0.1:8000
- интерактивная документация: http://127.0.0.1:8000/docs

## Примеры API
- `GET /books` — список книг.
- `POST /readers` — создать читателя.
- `POST /loans` — выдать экземпляр книги.
- `POST /returns/{loan_id}` — оформить возврат.

Пример создания читателя:
```json
{"full_name":"Иванов Иван Иванович","phone":"+7-900-000-00-00","email":"ivan@example.com"}
```

Пример выдачи:
```json
{"reader_id":1,"employee_id":1,"copy_id":1,"due_date":"2027-01-15T12:00:00"}
```

## GitHub
Создайте новый пустой репозиторий на GitHub, например `LibraryManagement-Python`.
Затем в терминале из папки проекта выполните:
```bash
git init
git add .
git commit -m "Initial Python library management project"
git branch -M main
git remote add origin https://github.com/ВАШ_ЛОГИН/LibraryManagement-Python.git
git push -u origin main
```
Замените `ВАШ_ЛОГИН` на свой логин GitHub.

## Примечание
База `library.db` создается автоматически при первом запуске. При первом запуске приложение добавляет демонстрационного сотрудника, жанр, издательство, автора, книгу и экземпляр.
