"""
Main FastAPI application for the todo web application.
"""
from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, status, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from typing import List
from sqlmodel import Session, select
from .database.database import create_db_and_tables, get_session
from .models.models import (
    Task, TaskCreate, TaskUpdate, TaskPublic,
    User, UserCreate, UserPublic
)
from .auth.auth import create_access_token
from .middleware.middleware import verify_user_token


# Context manager for lifespan events
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables on startup
    create_db_and_tables()
    yield


# Create FastAPI app with lifespan
app = FastAPI(
    title="Todo API",
    description="REST API for the todo application",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, restrict this to your frontend domain
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    """Health check endpoint."""
    return {"message": "Todo API is running!"}


@app.get("/health")
def health_check():
    """Detailed health check endpoint."""
    return {
        "status": "healthy",
        "service": "todo-api",
        "version": "0.1.0"
    }


# Task endpoints - Updated to use authentication
@app.get("/api/tasks", response_model=List[TaskPublic])
def get_tasks(request: Request, session: Session = Depends(get_session)):
    """Get all tasks for the authenticated user."""
    current_user = verify_user_token(request, session)
    statement = select(Task).where(Task.user_id == current_user.id)
    tasks = session.exec(statement).all()
    return tasks


@app.post("/api/tasks", response_model=TaskPublic, status_code=status.HTTP_201_CREATED)
def create_task(request: Request, task: TaskCreate, session: Session = Depends(get_session)):
    """Create a new task for the authenticated user."""
    current_user = verify_user_token(request, session)
    db_task = Task.model_validate({**task.model_dump(), "user_id": current_user.id})
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


@app.get("/api/tasks/{task_id}", response_model=TaskPublic)
def get_task(request: Request, task_id: int, session: Session = Depends(get_session)):
    """Get a specific task for the authenticated user."""
    current_user = verify_user_token(request, session)
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user.id)
    task = session.exec(statement).first()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.put("/api/tasks/{task_id}", response_model=TaskPublic)
def update_task(request: Request, task_id: int, task_update: TaskUpdate, session: Session = Depends(get_session)):
    """Update a specific task for the authenticated user."""
    current_user = verify_user_token(request, session)
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user.id)
    db_task = session.exec(statement).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    # Update fields
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)

    db_task.updated_at = datetime.now()
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


@app.delete("/api/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(request: Request, task_id: int, session: Session = Depends(get_session)):
    """Delete a specific task for the authenticated user."""
    current_user = verify_user_token(request, session)
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user.id)
    db_task = session.exec(statement).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    session.delete(db_task)
    session.commit()
    return


@app.patch("/api/tasks/{task_id}/complete", response_model=TaskPublic)
def toggle_task_completion(request: Request, task_id: int, session: Session = Depends(get_session)):
    """Toggle completion status of a task for the authenticated user."""
    current_user = verify_user_token(request, session)
    statement = select(Task).where(Task.id == task_id, Task.user_id == current_user.id)
    db_task = session.exec(statement).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    db_task.completed = not db_task.completed
    db_task.updated_at = datetime.now()
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task


# User endpoints
@app.post("/api/users", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate, session: Session = Depends(get_session)):
    """Create a new user."""
    db_user = User(
        id=user.email,  # Using email as ID for simplicity in this demo
        email=user.email,
        name=user.name
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user  # Fixed: was return db_task


@app.get("/api/users/{user_id}", response_model=UserPublic)
def get_user(user_id: str, session: Session = Depends(get_session)):
    """Get a specific user."""
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# Authentication endpoints
@app.post("/api/auth/login")
def login(email: str, password: str, session: Session = Depends(get_session)):
    """Login endpoint that returns a JWT token."""
    # In a real implementation, we would verify the password
    # For this demo, we'll just check if the user exists
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(data={"sub": user.id})
    return {"access_token": access_token, "token_type": "bearer"}