# Module 05 – Python Application Development
## Project: Task Manager REST API using FastAPI and SQLite

A beginner-friendly, documented REST API demonstrating:
- FastAPI application setup and routing
- REST endpoints and HTTP methods (GET, POST, PUT, DELETE)
- SQLite database integration
- CRUD operations using SQL
- API-key authentication
- Pydantic schema validation
- Automated endpoint tests with pytest

## 1. Requirements
- Python 3.10+
- pip

## 2. Setup
```bash
# Create and activate a virtual environment (recommended)
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

## 3. Run the API
```bash
uvicorn app.main:app --reload
```
Open:
- API base URL: http://127.0.0.1:8000
- Interactive Swagger docs: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 4. Authentication
For this learning project, protected endpoints require this HTTP header:
```text
X-API-Key: dev-secret-key-change-me
```
This is a demonstration key only. Change it before using the project beyond local learning. For production, use environment variables and a proper authentication/authorization design.

## 5. Main endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API health/info |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List tasks |
| GET | `/tasks/{task_id}` | Get one task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

All `/tasks` endpoints require the API-key header.

## 6. Try it in Swagger UI
1. Start the server.
2. Visit http://127.0.0.1:8000/docs.
3. Click **Authorize** if shown, or open an endpoint and add `X-API-Key` under headers.
4. Try POST `/tasks` with:
```json
{
  "title": "Complete Module 05",
  "description": "Build and test a FastAPI project",
  "completed": false
}
```
5. Try GET, PUT, and DELETE endpoints.

## 7. Run tests
In a second terminal, with the virtual environment active:
```bash
pytest -v
```

## 8. Database
The application creates `tasks.db` automatically in the project folder when it starts. The table is created if it does not exist. The database file is generated at runtime and does not need to be committed.

## 9. Project structure
```text
Module_05_Python_Application_Development/
├── app/
│   ├── __init__.py
│   └── main.py
├── tests/
│   └── test_api.py
├── Learning_Notes.md
├── LinkedIn_Post.md
├── requirements.txt
├── .gitignore
└── README.md
```

## 10. Learning note
This is an educational starter project. Do not expose the demo API key publicly or deploy it as-is. Before deployment, configure secrets using environment variables, add HTTPS, improve authentication, and review database/security practices.
