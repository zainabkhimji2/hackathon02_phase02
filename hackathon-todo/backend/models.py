from sqlmodel import SQLModel, Field, Relationship, create_engine
from typing import Optional, TYPE_CHECKING
from datetime import datetime, UTC
import uuid

if TYPE_CHECKING:
    from .models import Task

class UserBase(SQLModel):
    email: str = Field(unique=True, index=True)
    username: str = Field(unique=True, index=True)


class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC))

    # Relationship to tasks
    tasks: list["Task"] = Relationship(back_populates="user")


class TaskBase(SQLModel):
    title: str = Field(min_length=1, max_length=200)
    description: Optional[str] = Field(default=None, max_length=1000)
    is_completed: bool = Field(default=False, index=True)  # Index for filtering by completion status
    priority: Optional[str] = Field(default="medium", max_length=20, index=True)  # low, medium, high - index for filtering by priority
    due_date: Optional[datetime] = Field(default=None, index=True)  # Index for sorting and filtering by due date
    tags: Optional[str] = Field(default=None, max_length=500, index=True)  # comma-separated tags - index for filtering by tags
    # Recurring task fields
    recurrence_rule: Optional[str] = Field(default=None, max_length=500)  # iCal RRULE format
    parent_task_id: Optional[uuid.UUID] = Field(default=None, foreign_key="task.id", index=True)  # For recurring task instances - index for filtering by parent
    last_occurrence_date: Optional[datetime] = Field(default=None)  # For parent recurring task


class Task(TaskBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", index=True)  # Index for filtering by user
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC), index=True)  # Index for sorting by creation date
    updated_at: datetime = Field(default_factory=lambda: datetime.now(UTC), index=True)  # Index for sorting by update date

    # Relationship to user
    user: User = Relationship(back_populates="tasks")

    # Relationships for recurring tasks
    parent_task: "Task" = Relationship(back_populates="child_tasks", sa_relationship_kwargs={"remote_side": "Task.id"})
    child_tasks: list["Task"] = Relationship(back_populates="parent_task")


# Create tables function
def create_db_and_tables(engine):
    SQLModel.metadata.create_all(bind=engine)