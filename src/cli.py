"""
Command-line interface for the todo application.
"""

import sys
from typing import Optional
import click
from .models import InMemoryTaskStorage, Task


class TodoCLI:
    """
    Command-line interface for the todo application.
    """
    def __init__(self):
        self.storage = InMemoryTaskStorage()

    def display_tasks(self, tasks: list[Task], title: str = "Tasks"):
        """Display a list of tasks."""
        print(f"\n{title}:")
        print("-" * 40)

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"[{status}] {task.id}. {task.title}")
            if task.description:
                print(f"      {task.description}")
        print()

    def add_task(self, title: str, description: Optional[str] = None):
        """Add a new task."""
        try:
            task = self.storage.add_task(title, description)
            print(f"Added task: {task.title} (ID: {task.id})")
        except Exception as e:
            print(f"Error adding task: {e}")

    def list_tasks(self, status_filter: Optional[str] = None):
        """List all tasks or filter by status."""
        if status_filter == "completed":
            tasks = self.storage.get_completed_tasks()
            self.display_tasks(tasks, "Completed Tasks")
        elif status_filter == "pending":
            tasks = self.storage.get_pending_tasks()
            self.display_tasks(tasks, "Pending Tasks")
        else:
            tasks = self.storage.get_all_tasks()
            self.display_tasks(tasks, "All Tasks")

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None):
        """Update a task."""
        try:
            task = self.storage.update_task(task_id, title, description)
            if task:
                print(f"Updated task {task_id}: {task.title}")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Error updating task: {e}")

    def delete_task(self, task_id: int):
        """Delete a task."""
        try:
            if self.storage.delete_task(task_id):
                print(f"Deleted task with ID {task_id}")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Error deleting task: {e}")

    def complete_task(self, task_id: int):
        """Mark a task as complete."""
        try:
            if self.storage.complete_task(task_id):
                print(f"Marked task {task_id} as complete")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Error completing task: {e}")

    def pending_task(self, task_id: int):
        """Mark a task as pending."""
        try:
            if self.storage.pending_task(task_id):
                print(f"Marked task {task_id} as pending")
            else:
                print(f"Task with ID {task_id} not found.")
        except Exception as e:
            print(f"Error marking task as pending: {e}")


@click.group()
@click.pass_context
def cli(ctx):
    """Todo application command-line interface."""
    ctx.ensure_object(TodoCLI)


@cli.command()
@click.argument('title')
@click.option('--description', '-d', help='Task description')
@click.pass_obj
def add(todo_cli, title, description):
    """Add a new task."""
    todo_cli.add_task(title, description)


@cli.command()
@click.option('--status', '-s', type=click.Choice(['all', 'pending', 'completed']),
              default='all', help='Filter tasks by status')
@click.pass_obj
def list(todo_cli, status):
    """List all tasks."""
    if status == 'all':
        status = None
    todo_cli.list_tasks(status)


@cli.command()
@click.argument('task_id', type=int)
@click.option('--title', help='New title for the task')
@click.option('--description', '-d', help='New description for the task')
@click.pass_obj
def update(todo_cli, task_id, title, description):
    """Update a task."""
    todo_cli.update_task(task_id, title, description)


@cli.command()
@click.argument('task_id', type=int)
@click.pass_obj
def delete(todo_cli, task_id):
    """Delete a task."""
    todo_cli.delete_task(task_id)


@cli.command()
@click.argument('task_id', type=int)
@click.pass_obj
def complete(todo_cli, task_id):
    """Mark a task as complete."""
    todo_cli.complete_task(task_id)


@cli.command()
@click.argument('task_id', type=int)
@click.pass_obj
def pending(todo_cli, task_id):
    """Mark a task as pending."""
    todo_cli.pending_task(task_id)


if __name__ == "__main__":
    cli()