"""
Clean tests for the FastAPI backend using in-memory database for each test.
"""
import pytest
from fastapi.testclient import TestClient
from main import app
from sqlmodel import create_engine, Session, SQLModel
from src.database import get_session


def get_test_session():
    """Get a test database session with in-memory database."""
    # Create an in-memory SQLite database for testing
    test_engine = create_engine("sqlite:///:memory:", echo=False)
    from src.models import User, Task
    User.metadata.create_all(test_engine)
    Task.metadata.create_all(test_engine)

    with Session(test_engine) as session:
        yield session


def test_read_root():
    """Test the root endpoint."""
    # Override the get_session dependency
    app.dependency_overrides[get_session] = get_test_session

    with TestClient(app) as client:
        response = client.get("/")
        assert response.status_code == 200
        assert response.json() == {"message": "Todo API is running!"}

    # Remove the override
    app.dependency_overrides.pop(get_session)


def test_health_check():
    """Test the health check endpoint."""
    # Override the get_session dependency
    app.dependency_overrides[get_session] = get_test_session

    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert data["service"] == "todo-api"

    # Remove the override
    app.dependency_overrides.pop(get_session)


def test_create_and_get_user():
    """Test creating and getting a user."""
    # Override the get_session dependency
    app.dependency_overrides[get_session] = get_test_session

    with TestClient(app) as client:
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

    # Remove the override
    app.dependency_overrides.pop(get_session)


def test_task_lifecycle():
    """Test the full lifecycle of a task."""
    # Override the get_session dependency
    app.dependency_overrides[get_session] = get_test_session

    with TestClient(app) as client:
        user_id = "testuser3@example.com"  # Different user ID to avoid conflicts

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

    # Remove the override
    app.dependency_overrides.pop(get_session)


if __name__ == "__main__":
    pytest.main([__file__])