"""
Comprehensive tests for the todo console application - Phase I
"""
import pytest
from src.models import InMemoryTaskStorage, Task
from src.cli import TodoCLI
from src.main import TodoConsoleApp


class TestInMemoryTaskStorage:
    """Test the in-memory task storage functionality."""

    def test_initial_state(self):
        """Test that storage starts empty."""
        storage = InMemoryTaskStorage()
        assert len(storage.get_all_tasks()) == 0
        assert len(storage.get_pending_tasks()) == 0
        assert len(storage.get_completed_tasks()) == 0

    def test_add_task_basic(self):
        """Test adding a basic task."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description is None
        assert not task.completed

    def test_add_task_with_description(self):
        """Test adding a task with description."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task", "Test description")

        assert task.id == 1
        assert task.title == "Test task"
        assert task.description == "Test description"
        assert not task.completed

    def test_multiple_tasks_sequential_ids(self):
        """Test that tasks get sequential IDs."""
        storage = InMemoryTaskStorage()
        task1 = storage.add_task("Task 1")
        task2 = storage.add_task("Task 2")
        task3 = storage.add_task("Task 3")

        assert task1.id == 1
        assert task2.id == 2
        assert task3.id == 3

    def test_get_task_by_id(self):
        """Test retrieving a task by ID."""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Test task", "Test description")

        retrieved_task = storage.get_task(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == original_task.title
        assert retrieved_task.description == original_task.description

    def test_get_nonexistent_task(self):
        """Test retrieving a non-existent task returns None."""
        storage = InMemoryTaskStorage()

        task = storage.get_task(999)

        assert task is None

    def test_get_all_tasks(self):
        """Test retrieving all tasks."""
        storage = InMemoryTaskStorage()
        task1 = storage.add_task("Task 1")
        task2 = storage.add_task("Task 2")

        tasks = storage.get_all_tasks()

        assert len(tasks) == 2
        assert task1 in tasks
        assert task2 in tasks

    def test_update_task_title_only(self):
        """Test updating only the title of a task."""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Original title", "Original description")

        updated_task = storage.update_task(original_task.id, "New title")

        assert updated_task is not None
        assert updated_task.title == "New title"
        assert updated_task.description == "Original description"  # Should remain unchanged

    def test_update_task_description_only(self):
        """Test updating only the description of a task."""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Original title", "Original description")

        updated_task = storage.update_task(original_task.id, description="New description")

        assert updated_task is not None
        assert updated_task.title == "Original title"  # Should remain unchanged
        assert updated_task.description == "New description"

    def test_update_task_both_fields(self):
        """Test updating both title and description."""
        storage = InMemoryTaskStorage()
        original_task = storage.add_task("Original title", "Original description")

        updated_task = storage.update_task(original_task.id, "New title", "New description")

        assert updated_task is not None
        assert updated_task.title == "New title"
        assert updated_task.description == "New description"

    def test_update_nonexistent_task(self):
        """Test updating a non-existent task returns None."""
        storage = InMemoryTaskStorage()

        result = storage.update_task(999, "New title")

        assert result is None

    def test_complete_task(self):
        """Test marking a task as complete."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        # Initially not completed
        assert not task.completed

        # Mark as complete
        success = storage.complete_task(task.id)

        assert success
        assert task.completed

    def test_complete_nonexistent_task(self):
        """Test marking a non-existent task as complete."""
        storage = InMemoryTaskStorage()

        success = storage.complete_task(999)

        assert not success

    def test_pending_task(self):
        """Test marking a task as pending."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")
        storage.complete_task(task.id)  # First mark as complete

        # Should be completed now
        assert task.completed

        # Mark as pending
        success = storage.pending_task(task.id)

        assert success
        assert not task.completed

    def test_pending_nonexistent_task(self):
        """Test marking a non-existent task as pending."""
        storage = InMemoryTaskStorage()

        success = storage.pending_task(999)

        assert not success

    def test_delete_task(self):
        """Test deleting a task."""
        storage = InMemoryTaskStorage()
        task = storage.add_task("Test task")

        # Verify task exists
        assert storage.get_task(task.id) is not None

        # Delete task
        success = storage.delete_task(task.id)

        assert success
        assert storage.get_task(task.id) is None
        assert len(storage.get_all_tasks()) == 0

    def test_delete_nonexistent_task(self):
        """Test deleting a non-existent task."""
        storage = InMemoryTaskStorage()

        success = storage.delete_task(999)

        assert not success

    def test_get_pending_tasks(self):
        """Test retrieving only pending tasks."""
        storage = InMemoryTaskStorage()
        pending_task1 = storage.add_task("Pending 1")
        pending_task2 = storage.add_task("Pending 2")
        completed_task = storage.add_task("Completed")
        storage.complete_task(completed_task.id)

        pending_tasks = storage.get_pending_tasks()

        assert len(pending_tasks) == 2
        assert pending_task1 in pending_tasks
        assert pending_task2 in pending_tasks
        assert completed_task not in pending_tasks

    def test_get_completed_tasks(self):
        """Test retrieving only completed tasks."""
        storage = InMemoryTaskStorage()
        pending_task = storage.add_task("Pending")
        completed_task1 = storage.add_task("Completed 1")
        completed_task2 = storage.add_task("Completed 2")
        storage.complete_task(completed_task1.id)
        storage.complete_task(completed_task2.id)

        completed_tasks = storage.get_completed_tasks()

        assert len(completed_tasks) == 2
        assert completed_task1 in completed_tasks
        assert completed_task2 in completed_tasks
        assert pending_task not in completed_tasks

    def test_task_str_representation(self):
        """Test string representation of tasks."""
        storage = InMemoryTaskStorage()
        pending_task = storage.add_task("Pending task")
        completed_task = storage.add_task("Completed task")
        storage.complete_task(completed_task.id)

        pending_str = str(pending_task)
        completed_str = str(completed_task)

        assert "[○] 1. Pending task" in pending_str
        assert "[✓] 2. Completed task" in completed_str


class TestTodoCLI:
    """Test the CLI functionality."""

    def test_add_task(self, capsys):
        """Test adding a task via CLI."""
        cli = TodoCLI()
        cli.add_task("CLI Test Task", "CLI Test Description")

        captured = capsys.readouterr()
        assert "Added task: CLI Test Task" in captured.out

    def test_list_tasks_empty(self, capsys):
        """Test listing tasks when none exist."""
        cli = TodoCLI()
        cli.list_tasks()

        captured = capsys.readouterr()
        assert "All Tasks:" in captured.out
        assert "No tasks found." in captured.out

    def test_list_tasks_with_items(self, capsys):
        """Test listing tasks when some exist."""
        cli = TodoCLI()
        cli.storage.add_task("Test Task", "Test Description")

        cli.list_tasks()

        captured = capsys.readouterr()
        assert "All Tasks:" in captured.out
        assert "Test Task" in captured.out

    def test_list_completed_tasks(self, capsys):
        """Test listing completed tasks."""
        cli = TodoCLI()
        task = cli.storage.add_task("Test Task")
        cli.storage.complete_task(task.id)

        cli.list_tasks("completed")

        captured = capsys.readouterr()
        assert "Completed Tasks:" in captured.out
        assert "Test Task" in captured.out

    def test_list_pending_tasks(self, capsys):
        """Test listing pending tasks."""
        cli = TodoCLI()
        cli.storage.add_task("Test Task")

        cli.list_tasks("pending")

        captured = capsys.readouterr()
        assert "Pending Tasks:" in captured.out
        assert "Test Task" in captured.out

    def test_update_existing_task(self, capsys):
        """Test updating an existing task."""
        cli = TodoCLI()
        task = cli.storage.add_task("Original Title", "Original Description")

        cli.update_task(task.id, "New Title", "New Description")

        captured = capsys.readouterr()
        assert f"Updated task {task.id}: New Title" in captured.out

        # Verify the task was actually updated
        updated_task = cli.storage.get_task(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_nonexistent_task(self, capsys):
        """Test updating a non-existent task."""
        cli = TodoCLI()

        cli.update_task(999, "New Title")

        captured = capsys.readouterr()
        assert "not found" in captured.out

    def test_delete_existing_task(self, capsys):
        """Test deleting an existing task."""
        cli = TodoCLI()
        task = cli.storage.add_task("Test Task")

        cli.delete_task(task.id)

        captured = capsys.readouterr()
        assert f"Deleted task with ID {task.id}" in captured.out
        assert cli.storage.get_task(task.id) is None

    def test_delete_nonexistent_task(self, capsys):
        """Test deleting a non-existent task."""
        cli = TodoCLI()

        cli.delete_task(999)

        captured = capsys.readouterr()
        assert "not found" in captured.out

    def test_complete_existing_task(self, capsys):
        """Test completing an existing task."""
        cli = TodoCLI()
        task = cli.storage.add_task("Test Task")

        cli.complete_task(task.id)

        captured = capsys.readouterr()
        assert f"Marked task {task.id} as complete" in captured.out
        assert cli.storage.get_task(task.id).completed

    def test_complete_nonexistent_task(self, capsys):
        """Test completing a non-existent task."""
        cli = TodoCLI()

        cli.complete_task(999)

        captured = capsys.readouterr()
        assert "not found" in captured.out

    def test_pending_existing_task(self, capsys):
        """Test marking an existing task as pending."""
        cli = TodoCLI()
        task = cli.storage.add_task("Test Task")
        cli.storage.complete_task(task.id)  # First mark as complete

        cli.pending_task(task.id)

        captured = capsys.readouterr()
        assert f"Marked task {task.id} as pending" in captured.out
        assert not cli.storage.get_task(task.id).completed

    def test_pending_nonexistent_task(self, capsys):
        """Test marking a non-existent task as pending."""
        cli = TodoCLI()

        cli.pending_task(999)

        captured = capsys.readouterr()
        assert "not found" in captured.out


class TestTodoConsoleApp:
    """Test the console application functionality."""

    def test_app_initialization(self):
        """Test that the console app initializes correctly."""
        app = TodoConsoleApp()

        assert app.running is True
        assert app.storage is not None
        assert isinstance(app.storage, InMemoryTaskStorage)

    def test_app_storage_accessibility(self):
        """Test that the app can access its storage."""
        app = TodoConsoleApp()
        task = app.storage.add_task("App Test Task")

        all_tasks = app.storage.get_all_tasks()

        assert len(all_tasks) == 1
        assert all_tasks[0].title == "App Test Task"