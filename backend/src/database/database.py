"""
Database connection and setup for the todo application.
"""
from sqlmodel import create_engine, Session
from ..models.models import User, Task
import os

# Get database URL from environment, default to SQLite for development
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_app_dev.db")

# Create engine
engine = create_engine(DATABASE_URL, echo=False)


def create_db_and_tables():
    """Create database tables."""
    User.metadata.create_all(engine)
    Task.metadata.create_all(engine)


def get_session():
    """Get database session."""
    create_db_and_tables()  # Ensure tables exist
    with Session(engine) as session:
        yield session