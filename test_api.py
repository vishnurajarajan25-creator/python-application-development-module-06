"""Endpoint tests using a temporary SQLite database."""
from fastapi.testclient import TestClient
import app.main as main


def setup_function():
    # Each test starts with a fresh temporary database.
    main.DATABASE_PATH = main.BASE_DIR / "test_tasks.db"
    if main.DATABASE_PATH.exists():
        main.DATABASE_PATH.unlink()
    main.init_db()


def teardown_function():
    if main.DATABASE_PATH.exists():
        main.DATABASE_PATH.unlink()


client = TestClient(main.app)
HEADERS = {"X-API-Key": "dev-secret-key-change-me"}


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert "running" in response.json()["message"]


def test_authentication_required():
    response = client.get("/tasks")
    assert response.status_code == 401


def test_create_list_update_delete_task():
    created = client.post(
        "/tasks",
        headers=HEADERS,
        json={"title": "Learn FastAPI", "description": "Module 05", "completed": False},
    )
    assert created.status_code == 201
    task = created.json()
    task_id = task["id"]

    listed = client.get("/tasks", headers=HEADERS)
    assert listed.status_code == 200
    assert len(listed.json()) == 1

    updated = client.put(
        f"/tasks/{task_id}",
        headers=HEADERS,
        json={"completed": True},
    )
    assert updated.status_code == 200
    assert updated.json()["completed"] is True

    deleted = client.delete(f"/tasks/{task_id}", headers=HEADERS)
    assert deleted.status_code == 200

    missing = client.get(f"/tasks/{task_id}", headers=HEADERS)
    assert missing.status_code == 404


def test_validation_rejects_empty_title():
    response = client.post(
        "/tasks",
        headers=HEADERS,
        json={"title": "", "description": "Invalid task"},
    )
    assert response.status_code == 422
