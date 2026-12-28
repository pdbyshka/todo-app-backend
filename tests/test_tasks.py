from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_task():
    response = client.post("/tasks", json={"title": "test task"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "test task"
    assert data["completed"] is False


def test_read_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_nonexistent_task():
    response = client.delete("/tasks/does-not-exist")
    assert response.status_code == 404
