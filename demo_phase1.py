#!/usr/bin/env python3
"""
Demonstration script for Phase I: Todo In-Memory Python Console App
"""

from src.models import InMemoryTaskStorage
from src.cli import TodoCLI
from src.main import TodoConsoleApp


def demo_models_layer():
    """Demonstrate the models layer functionality."""
    print("=== DEMO: Models Layer ===")
    storage = InMemoryTaskStorage()

    # Add some tasks
    print("\n1. Adding tasks...")
    task1 = storage.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"   Added: {task1.title} (ID: {task1.id})")

    task2 = storage.add_task("Complete project", "Finish the hackathon project")
    print(f"   Added: {task2.title} (ID: {task2.id})")

    task3 = storage.add_task("Exercise", "Go for a run in the morning")
    print(f"   Added: {task3.title} (ID: {task3.id})")

    # List all tasks
    print("\n2. Listing all tasks...")
    all_tasks = storage.get_all_tasks()
    for task in all_tasks:
        print(f"   {task}")

    # Mark a task as complete
    print("\n3. Marking task as complete...")
    storage.complete_task(task1.id)
    print(f"   Marked task {task1.id} as complete")

    # List pending tasks
    print("\n4. Listing pending tasks...")
    pending_tasks = storage.get_pending_tasks()
    for task in pending_tasks:
        print(f"   {task}")

    # List completed tasks
    print("\n5. Listing completed tasks...")
    completed_tasks = storage.get_completed_tasks()
    for task in completed_tasks:
        print(f"   {task}")

    # Update a task
    print("\n6. Updating a task...")
    updated_task = storage.update_task(task2.id, "Complete hackathon project", "Finish Phase I implementation")
    print(f"   Updated: {updated_task.title}")

    # Delete a task
    print("\n7. Deleting a task...")
    storage.delete_task(task3.id)
    print(f"   Deleted task {task3.id}")

    # Final list
    print("\n8. Final list of all tasks...")
    final_tasks = storage.get_all_tasks()
    for task in final_tasks:
        print(f"   {task}")

    print("\n=== END DEMO: Models Layer ===\n")


def demo_cli_layer():
    """Demonstrate the CLI layer functionality."""
    print("=== DEMO: CLI Layer ===")
    cli = TodoCLI()

    print("\n1. Adding tasks via CLI...")
    cli.add_task("CLI Task 1", "First CLI task")
    cli.add_task("CLI Task 2", "Second CLI task")

    print("\n2. Listing all tasks via CLI...")
    cli.list_tasks()

    print("\n3. Marking a task as complete via CLI...")
    # Get the first task ID
    tasks = cli.storage.get_all_tasks()
    if tasks:
        first_task_id = tasks[0].id
        cli.complete_task(first_task_id)

    print("\n4. Listing completed tasks via CLI...")
    cli.list_tasks("completed")

    print("\n=== END DEMO: CLI Layer ===\n")


def demo_console_app():
    """Demonstrate the console application structure."""
    print("=== DEMO: Console Application ===")
    print("The console application provides an interactive menu system:")
    print("  - Add Task")
    print("  - List All/Pending/Completed Tasks")
    print("  - Update Task")
    print("  - Delete Task")
    print("  - Mark Task as Complete/Pending")
    print("  - Exit")
    print("\nTo run the interactive application:")
    print("  python -m src.main")
    print("\nOr use the CLI directly:")
    print("  python -m src.cli add \"My Task\" --description \"Task description\"")
    print("  python -m src.cli list")
    print("  python -m src.cli complete 1")
    print("  python -m src.cli delete 1")
    print("\n=== END DEMO: Console Application ===\n")


def main():
    """Run all demonstrations."""
    print("HACKATHON II: TODO APPLICATION - PHASE I DEMONSTRATION")
    print("=" * 55)

    demo_models_layer()
    demo_cli_layer()
    demo_console_app()

    print("PHASE I IMPLEMENTATION COMPLETE!")
    print("✓ In-memory task storage")
    print("✓ Task CRUD operations")
    print("✓ Command-line interface")
    print("✓ Interactive console application")
    print("✓ Comprehensive test coverage")


if __name__ == "__main__":
    main()