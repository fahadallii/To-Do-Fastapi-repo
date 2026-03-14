# Todo App — FastAPI + PostgreSQL + HTML/JS

A full-stack todo application with a CRUD REST API, PostgreSQL database, and a clean frontend.

## Project Structure

```
todo-app/
├── main.py          # FastAPI app + route handlers
├── database.py      # SQLAlchemy engine + session
├── models.py        # ORM table definitions
├── schemas.py       # Pydantic request/response models
├── crud.py          # Database operations
├── requirements.txt
└── static/
    └── index.html   # Frontend (HTML + JS)
```

## Setup & Run

### 1. PostgreSQL — create the database

```bash
psql -U postgres
CREATE DATABASE tododb;
\q
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure database URL (optional)

By default the app connects to:
```
postgresql://postgres:password@localhost:5432/tododb
```

Override it with an environment variable:
```bash
export DATABASE_URL="postgresql://user:pass@localhost:5432/tododb"
```

Or create a `.env` file:
```
DATABASE_URL=postgresql://user:pass@localhost:5432/tododb
```

### 4. Run the server

```bash
uvicorn main:app --reload
```

Open **http://localhost:8000** in your browser.

---

## API Endpoints

| Method | Path            | Description          |
|--------|-----------------|----------------------|
| GET    | /tasks          | Get all tasks        |
| POST   | /tasks          | Create a new task    |
| PATCH  | /tasks/{id}     | Toggle completed     |
| DELETE | /tasks/{id}     | Delete a task        |

Interactive API docs available at **http://localhost:8000/docs**

---

## Features

- Add tasks with Enter key or button click
- Mark tasks complete/incomplete (toggle)
- Delete tasks
- Filter by ALL / ACTIVE / DONE
- Live stats (total, done, remaining)
- All data persisted in PostgreSQL
