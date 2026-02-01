"""
Task model for the console todo application.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class Task(BaseModel):
    """
    Represents a single todo task.
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False
    created_at: datetime = datetime.now()

    def __str__(self) -> str:
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}. {self.title}"

    def mark_completed(self):
        """Mark the task as completed."""
        self.completed = True

    def mark_pending(self):
        """Mark the task as pending."""
        self.completed = False


class InMemoryTaskStorage:
    """
    In-memory storage for tasks.
    """
    def __init__(self):
        self._tasks = {}
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> Task:
        """Add a new task to storage."""
        task = Task(
            id=self._next_id,
            title=title,
            description=description
        )
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID."""
        return self._tasks.get(task_id)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks."""
        return list(self._tasks.values())

    def get_pending_tasks(self) -> list[Task]:
        """Get all pending tasks."""
        return [task for task in self._tasks.values() if not task.completed]

    def get_completed_tasks(self) -> list[Task]:
        """Get all completed tasks."""
        return [task for task in self._tasks.values() if task.completed]

    def update_task(self, task_id: int, title: Optional[str] = None,
                   description: Optional[str] = None) -> Optional[Task]:
        """Update a task's title or description."""
        task = self._tasks.get(task_id)
        if not task:
            return None

        if title is not None:
            task.title = title
        if description is not None:
            task.description = description

        return task

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID."""
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def complete_task(self, task_id: int) -> bool:
        """Mark a task as completed."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_completed()
            return True
        return False

    def pending_task(self, task_id: int) -> bool:
        """Mark a task as pending."""
        task = self._tasks.get(task_id)
        if task:
            task.mark_pending()
            return True
        return False