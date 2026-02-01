"""
Basic tests for the FastAPI backend.
"""
import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from main import app

client = TestClient(app)


def test_read_root():
    """Test the root endpoint."""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Todo API is running!"}


def test_health_check():
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["service"] == "todo-api"


def test_create_and_get_user():
    """Test creating and getting a user."""
    # Create a user
    user_data = {
        "email": "test@example.com",
        "name": "Test User"
    }
    response = client.post("/api/users", json=user_data)
    assert response.status_code == 201
    created_user = response.json()
    assert created_user["email"] == "test@example.com"
    assert created_user["name"] == "Test User"

    # Get the user
    user_id = created_user["id"]
    response = client.get(f"/api/users/{user_id}")
    assert response.status_code == 200
    retrieved_user = response.json()
    assert retrieved_user["id"] == user_id
    assert retrieved_user["email"] == "test@example.com"


def test_task_lifecycle():
    """Test the full lifecycle of a task."""
    user_id = "testuser2@example.com"  # Different user ID to avoid conflicts

    # Create a user first
    user_data = {
        "email": user_id,
        "name": "Test User"
    }
    response = client.post("/api/users", json=user_data)
    assert response.status_code == 201

    # Create a task
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    response = client.post(f"/api/{user_id}/tasks", json=task_data)
    assert response.status_code == 201
    created_task = response.json()
    assert created_task["title"] == "Test Task"
    assert created_task["description"] == "Test Description"
    assert created_task["completed"] is False
    assert created_task["user_id"] == user_id

    task_id = created_task["id"]

    # Get the specific task
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 200
    retrieved_task = response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == "Test Task"

    # Get all tasks for the user
    response = client.get(f"/api/{user_id}/tasks")
    assert response.status_code == 200
    tasks = response.json()
    assert len(tasks) == 1
    assert tasks[0]["id"] == task_id

    # Update the task
    update_data = {
        "title": "Updated Task",
        "description": "Updated Description"
    }
    response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data)
    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["title"] == "Updated Task"
    assert updated_task["description"] == "Updated Description"

    # Toggle task completion
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete")
    assert response.status_code == 200
    toggled_task = response.json()
    assert toggled_task["completed"] is True

    # Delete the task
    response = client.delete(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 204

    # Verify task is deleted
    response = client.get(f"/api/{user_id}/tasks/{task_id}")
    assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__])