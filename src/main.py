"""
Main application entry point for the todo console application.
"""

import os
from typing import Optional
from .models import InMemoryTaskStorage, Task


class TodoConsoleApp:
    """
    Main console application class with interactive menu.
    """
    def __init__(self):
        self.storage = InMemoryTaskStorage()
        self.running = True

    def display_menu(self):
        """Display the main menu."""
        print("\n" + "="*50)
        print("TODO APPLICATION - MAIN MENU")
        print("="*50)
        print("1. Add Task")
        print("2. List All Tasks")
        print("3. List Pending Tasks")
        print("4. List Completed Tasks")
        print("5. Update Task")
        print("6. Delete Task")
        print("7. Mark Task as Complete")
        print("8. Mark Task as Pending")
        print("9. Exit")
        print("="*50)

    def get_user_input(self, prompt: str) -> str:
        """Get input from user with proper error handling."""
        try:
            return input(prompt).strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\nExiting application...")
            self.running = False
            return ""

    def add_task_interactive(self):
        """Interactive task addition."""
        print("\n--- Add New Task ---")
        title = self.get_user_input("Enter task title: ")

        if not title:
            print("Task title cannot be empty!")
            return

        description = self.get_user_input("Enter task description (optional, press Enter to skip): ")
        if not description:
            description = None

        task = self.storage.add_task(title, description)
        print(f"✓ Successfully added task: '{task.title}' (ID: {task.id})")

    def list_tasks_interactive(self, status_filter: Optional[str] = None):
        """Interactive task listing."""
        if status_filter == "completed":
            tasks = self.storage.get_completed_tasks()
            title = "COMPLETED TASKS"
        elif status_filter == "pending":
            tasks = self.storage.get_pending_tasks()
            title = "PENDING TASKS"
        else:
            tasks = self.storage.get_all_tasks()
            title = "ALL TASKS"

        print(f"\n--- {title} ---")
        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "✓" if task.completed else "○"
            print(f"[{status}] ID: {task.id} | {task.title}")
            if task.description:
                print(f"      Description: {task.description}")
            print("-" * 40)

    def update_task_interactive(self):
        """Interactive task update."""
        print("\n--- Update Task ---")
        try:
            task_id_str = self.get_user_input("Enter task ID to update: ")
            if not task_id_str:
                return
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID! Please enter a number.")
            return

        # Check if task exists
        task = self.storage.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}")
            return

        print(f"Current task: {task.title}")
        if task.description:
            print(f"Current description: {task.description}")

        new_title = self.get_user_input("Enter new title (press Enter to keep current): ")
        if not new_title:
            new_title = None

        new_description = self.get_user_input("Enter new description (press Enter to keep current): ")
        if not new_description:
            new_description = None

        updated_task = self.storage.update_task(task_id, new_title, new_description)
        if updated_task:
            print(f"✓ Successfully updated task ID {task_id}")
        else:
            print(f"✗ Failed to update task ID {task_id}")

    def delete_task_interactive(self):
        """Interactive task deletion."""
        print("\n--- Delete Task ---")
        try:
            task_id_str = self.get_user_input("Enter task ID to delete: ")
            if not task_id_str:
                return
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID! Please enter a number.")
            return

        # Show task before deletion
        task = self.storage.get_task(task_id)
        if not task:
            print(f"No task found with ID {task_id}")
            return

        print(f"You are about to delete: {task.title}")
        confirm = self.get_user_input("Are you sure? (y/N): ").lower()

        if confirm in ['y', 'yes']:
            if self.storage.delete_task(task_id):
                print(f"✓ Successfully deleted task ID {task_id}")
            else:
                print(f"✗ Failed to delete task ID {task_id}")
        else:
            print("Deletion cancelled.")

    def complete_task_interactive(self):
        """Interactive task completion."""
        print("\n--- Mark Task as Complete ---")
        try:
            task_id_str = self.get_user_input("Enter task ID to mark as complete: ")
            if not task_id_str:
                return
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID! Please enter a number.")
            return

        if self.storage.complete_task(task_id):
            print(f"✓ Successfully marked task ID {task_id} as complete")
        else:
            print(f"✗ Task with ID {task_id} not found")

    def pending_task_interactive(self):
        """Interactive task pending."""
        print("\n--- Mark Task as Pending ---")
        try:
            task_id_str = self.get_user_input("Enter task ID to mark as pending: ")
            if not task_id_str:
                return
            task_id = int(task_id_str)
        except ValueError:
            print("Invalid task ID! Please enter a number.")
            return

        if self.storage.pending_task(task_id):
            print(f"✓ Successfully marked task ID {task_id} as pending")
        else:
            print(f"✗ Task with ID {task_id} not found")

    def handle_choice(self, choice: str):
        """Handle user menu choice."""
        try:
            if choice == "1":
                self.add_task_interactive()
            elif choice == "2":
                self.list_tasks_interactive()
            elif choice == "3":
                self.list_tasks_interactive("pending")
            elif choice == "4":
                self.list_tasks_interactive("completed")
            elif choice == "5":
                self.update_task_interactive()
            elif choice == "6":
                self.delete_task_interactive()
            elif choice == "7":
                self.complete_task_interactive()
            elif choice == "8":
                self.pending_task_interactive()
            elif choice == "9":
                print("\nThank you for using the Todo application!")
                self.running = False
            else:
                print(f"\nInvalid choice: {choice}. Please select 1-9.")
        except Exception as e:
            print(f"An error occurred: {e}")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Console Application!")
        print("Manage your tasks efficiently with this simple tool.")

        while self.running:
            try:
                self.display_menu()
                choice = self.get_user_input("Enter your choice (1-9): ")

                if choice:
                    self.handle_choice(choice)

                # Pause to let user see the result
                if self.running:
                    input("\nPress Enter to continue...")

            except KeyboardInterrupt:
                print("\n\nExiting application...")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                input("\nPress Enter to continue...")


def main():
    """Main entry point for the console application."""
    app = TodoConsoleApp()
    app.run()


if __name__ == "__main__":
    main()