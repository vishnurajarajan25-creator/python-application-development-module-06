# Module 05 – Learning Notes
## Python Application Development with FastAPI and SQLite

### 1. What is FastAPI?
FastAPI is a Python framework for building APIs. It uses Python type hints and Pydantic models to validate request data and generate interactive API documentation.

### 2. Important concepts
- **Application:** The FastAPI object that holds routes and configuration.
- **Route/endpoint:** A URL path connected to a Python function.
- **HTTP methods:** GET reads data, POST creates data, PUT updates data, and DELETE removes data.
- **Request body:** Data sent by the client, commonly as JSON.
- **Response model:** A schema that describes and validates the API response.
- **Status code:** A number describing the result, such as 200, 201, 401, 404, or 422.

### 3. SQLite
SQLite is a lightweight relational database stored in a file. SQL statements are used to create tables and perform CRUD operations.

CRUD means:
- Create – `INSERT`
- Read – `SELECT`
- Update – `UPDATE`
- Delete – `DELETE`

Use parameterized SQL queries (`?` placeholders) rather than building SQL values from user input.

### 4. Authentication
This project uses a simple API key in the `X-API-Key` request header. The key is checked before protected endpoints run. This is only a learning demonstration; production systems need secure secret management and a stronger authentication design.

### 5. Schema validation
Pydantic models define the expected fields and constraints. For example, task titles must contain at least one character and cannot exceed 100 characters. FastAPI returns a validation error (422) when request data does not match the schema.

### 6. API testing
The project uses pytest and FastAPI's TestClient to check:
- The home route responds.
- Protected routes reject requests without an API key.
- A task can be created, listed, updated, and deleted.
- Invalid input is rejected.

### 7. How to run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/docs` to explore the API.

Run tests:
```bash
pytest -v
```

### 8. Endpoint reference
| Method | Path | Description |
|---|---|---|
| GET | `/` | API status |
| POST | `/tasks` | Create a task |
| GET | `/tasks` | List tasks |
| GET | `/tasks/{task_id}` | Retrieve one task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |

Protected routes require `X-API-Key: dev-secret-key-change-me`.

### 9. What I learned
I learned how to create REST endpoints, connect a Python API to SQLite, implement CRUD operations, validate JSON request bodies, add a basic API-key check, and test API behavior.

### 10. Future improvements
Use environment variables for secrets, add user accounts and role-based access, use migrations, add pagination and filtering, and deploy behind HTTPS.
