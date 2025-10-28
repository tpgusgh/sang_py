import pytest
from fastapi.testclient import TestClient
from database.orm import ToDo
from main import app
from database import repository
client = TestClient(app)


def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"ping": "pong"}


def test_get_todos(mocker):
    mocker.patch(
        "database.repository.ToDoRepository.get_todos",
        return_value=[
            ToDo(id=1, contents="Task 0", is_done=True),
            ToDo(id=2, contents="Task 1", is_done=False),
        ],
    )

    # ASC
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.json() == {
        "todos": [
            {"id": 1, "contents": "Task 0", "is_done": True},
            {"id": 2, "contents": "Task 1", "is_done": False},
        ]
    }

    # DESC
    response = client.get("/todos?order=DESC")
    assert response.status_code == 200
    assert response.json() == {
        "todos": [
            {"id": 2, "contents": "Task 1", "is_done": False},
            {"id": 1, "contents": "Task 0", "is_done": True},
        ]
    }


def test_get_todo_success(mocker):
    mocker.patch(
        "database.repository.ToDoRepository.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="Task", is_done=True),
    )
    response = client.get("/todos/1")
    assert response.status_code == 200
    assert response.json() == {"id": 1, "contents": "Task", "is_done": True}


def test_get_todo_not_found(mocker):
    mocker.patch("database.repository.ToDoRepository.get_todo_by_todo_id", return_value=None)
    response = client.get("/todos/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "ToDo Not Found"}


def test_update_todo_success(mocker):
    mocker.patch(
        "database.repository.ToDoRepository.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="Task", is_done=True),
    )
    mocker.patch(
        "database.repository.ToDoRepository.update_todo",
        return_value=ToDo(id=1, contents="Task", is_done=False),
    )

    response = client.patch("/todos/1", json={"is_done": False})
    assert response.status_code == 200
    assert response.json() == {"id": 1, "contents": "Task", "is_done": False}


def test_update_todo_not_found(mocker):
    mocker.patch("database.repository.ToDoRepository.get_todo_by_todo_id", return_value=None)
    response = client.patch("/todos/1", json={"is_done": True})
    assert response.status_code == 404
    assert response.json() == {"detail": "ToDo Not Found"}


def test_delete_todo_success(mocker):
    mocker.patch(
        "database.repository.ToDoRepository.get_todo_by_todo_id",
        return_value=ToDo(id=1, contents="Task", is_done=True),
    )
    mocker.patch("database.repository.ToDoRepository.delete_todo", return_value=None)

    response = client.delete("/todos/1")
    assert response.status_code == 204


def test_delete_todo_not_found(mocker):
    mocker.patch("database.repository.ToDoRepository.get_todo_by_todo_id", return_value=None)
    response = client.delete("/todos/1")
    assert response.status_code == 404
    assert response.json() == {"detail": "ToDo Not Found"}


def test_create_todo(mocker):
    mocker.patch(
        "database.repository.ToDoRepository.create_todo",
        return_value=ToDo(id=1, contents="New Task", is_done=False),
    )
