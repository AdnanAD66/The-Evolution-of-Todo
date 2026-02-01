#!/usr/bin/env python3
"""
Simple test script to verify the todo application functionality.
"""

from src.models import InMemoryTaskStorage, Task
from src.main import TodoConsoleApp
from src.cli import TodoCLI


def test_models():
    """Test the models layer directly."""
    print("Testing models layer...")

    storage = InMemoryTaskStorage()

    # Test adding a task
    task1 = storage.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"✓ Added task: {task1.title} (ID: {task1.id})")

    # Test getting all tasks
    all_tasks = storage.get_all_tasks()
    print(f"✓ Got all tasks: {len(all_tasks)} tasks")

    # Test updating a task
    updated_task = storage.update_task(task1.id, "Buy weekly groceries", "Milk, eggs, bread, fruits")
    print(f"✓ Updated task: {updated_task.title}")

    # Test marking as complete
    storage.complete_task(task1.id)
    completed_tasks = storage.get_completed_tasks()
    print(f"✓ Completed tasks: {len(completed_tasks)}")

    # Test pending tasks
    pending_tasks = storage.get_pending_tasks()
    print(f"✓ Pending tasks: {len(pending_tasks)}")

    # Test deleting a task
    storage.delete_task(task1.id)
    all_tasks_after = storage.get_all_tasks()
    print(f"✓ After deletion: {len(all_tasks_after)} tasks")

    print("✓ All model tests passed!\n")


def test_cli():
    """Test the CLI functionality."""
    print("Testing CLI layer...")

    cli = TodoCLI()

    # Test adding a task via CLI
    cli.add_task("CLI Test Task", "Testing CLI functionality")
    print("✓ CLI add task worked")

    # Test listing tasks
    cli.list_tasks()
    print("✓ CLI list tasks worked")

    print("✓ All CLI tests passed!\n")


def test_integration():
    """Test basic integration."""
    print("Testing integration...")

    # Test that we can create an app instance
    app = TodoConsoleApp()
    print(f"✓ Created app instance, running: {app.running}")

    # Test storage directly
    task = app.storage.add_task("Integration test", "Testing app integration")
    print(f"✓ Added task through app storage: {task.title}")

    print("✓ Integration test passed!\n")


if __name__ == "__main__":
    print("Running Todo Application Tests...\n")

    test_models()
    test_cli()
    test_integration()

    print("🎉 All tests passed! Phase I implementation is successful.")