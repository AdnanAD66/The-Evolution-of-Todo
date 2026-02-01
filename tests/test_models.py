"""
Tests for the todo console application.
"""
import pytest
from src.models import InMemoryTaskStorage, Task


def test_create_task():
    """Test creating a new task."""
    storage = InMemoryTaskStorage()
    task = storage.add_task("Test task", "Test description")

    assert task.id == 1
    assert task.title == "Test task"
    assert task.description == "Test description"
    assert task.completed is False


def test_get_task():
    """Test retrieving a task by ID."""
    storage = InMemoryTaskStorage()
    original_task = storage.add_task("Test task")

    retrieved_task = storage.get_task(original_task.id)

    assert retrieved_task is not None
    assert retrieved_task.id == original_task.id
    assert retrieved_task.title == original_task.title


def test_get_nonexistent_task():
    """Test retrieving a non-existent task."""
    storage = InMemoryTaskStorage()

    task = storage.get_task(999)

    assert task is None


def test_get_all_tasks():
    """Test retrieving all tasks."""
    storage = InMemoryTaskStorage()
    task1 = storage.add_task("Task 1")
    task2 = storage.add_task("Task 2")

    tasks = storage.get_all_tasks()

    assert len(tasks) == 2
    assert task1 in tasks
    assert task2 in tasks


def test_update_task():
    """Test updating a task."""
    storage = InMemoryTaskStorage()
    original_task = storage.add_task("Original title", "Original description")

    updated_task = storage.update_task(original_task.id, "New title", "New description")

    assert updated_task is not None
    assert updated_task.title == "New title"
    assert updated_task.description == "New description"


def test_complete_task():
    """Test marking a task as complete."""
    storage = InMemoryTaskStorage()
    task = storage.add_task("Test task")

    # Initially not completed
    assert task.completed is False

    # Mark as complete
    success = storage.complete_task(task.id)

    assert success is True
    assert task.completed is True


def test_delete_task():
    """Test deleting a task."""
    storage = InMemoryTaskStorage()
    task = storage.add_task("Test task")

    # Verify task exists
    assert storage.get_task(task.id) is not None

    # Delete task
    success = storage.delete_task(task.id)

    assert success is True
    assert storage.get_task(task.id) is None


def test_get_pending_and_completed_tasks():
    """Test filtering tasks by completion status."""
    storage = InMemoryTaskStorage()
    pending_task = storage.add_task("Pending task")
    completed_task = storage.add_task("Completed task")
    storage.complete_task(completed_task.id)

    pending_tasks = storage.get_pending_tasks()
    completed_tasks = storage.get_completed_tasks()

    assert len(pending_tasks) == 1
    assert pending_tasks[0].id == pending_task.id

    assert len(completed_tasks) == 1
    assert completed_tasks[0].id == completed_task.id