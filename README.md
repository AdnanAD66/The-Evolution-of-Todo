# Todo Application - Hackathon II: The Evolution of Todo

This is a todo application developed as part of the Hackathon II challenge, implementing the evolution from a simple console app to a full-featured cloud-native AI system.

## Phase I: Todo In-Memory Python Console App

The current implementation is Phase I of the project, featuring a command-line interface todo application with in-memory storage.

### Features

- Add new tasks with titles and optional descriptions
- List all tasks, pending tasks, or completed tasks
- Update existing tasks
- Delete tasks
- Mark tasks as complete or pending
- Interactive menu-driven interface

### Prerequisites

- Python 3.11 or higher

### Installation

1. Clone the repository
2. Install dependencies:

```bash
pip install -e .
```

Or for development:

```bash
pip install -e ".[dev]"
```

### Usage

Run the interactive console application:

```bash
python -m src.main
```

Or use the command-line interface:

```bash
# Add a task
python -m src.cli add "Buy groceries" --description "Milk, eggs, bread"

# List all tasks
python -m src.cli list

# List only pending tasks
python -m src.cli list --status pending

# Complete a task
python -m src.cli complete 1

# Update a task
python -m src.cli update 1 --title "Buy weekly groceries"

# Delete a task
python -m src.cli delete 1
```

### Project Structure

- `src/main.py`: Main interactive console application
- `src/cli.py`: Command-line interface
- `src/models.py`: Task models and in-memory storage
- `pyproject.toml`: Project configuration and dependencies

### Testing

Run the tests (after Phase I is complete):

```bash
pytest tests/
```