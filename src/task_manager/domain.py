"""Core domain models for the terminal task manager."""

from dataclasses import dataclass
from enum import Enum

from task_manager.errors import (
    InvalidDescriptionError,
    InvalidStatusError,
    InvalidTaskIdError,
)


class TaskStatus(Enum):
    """Allowed states for a task."""

    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


@dataclass
class Task:
    """A task managed by the application."""

    id: int
    description: str
    status: TaskStatus = TaskStatus.NOT_STARTED

    def __post_init__(self) -> None:
        # A Boolean counts as an integer in Python, so check it separately.
        if isinstance(self.id, bool) or not isinstance(self.id, int):
            raise InvalidTaskIdError("Task ID must be an integer.")

        if self.id <= 0:
            raise InvalidTaskIdError("Task ID must be greater than zero.")

        if not isinstance(self.description, str):
            raise InvalidDescriptionError("Task description must be a string.")

        cleaned_description = self.description.strip()

        if not cleaned_description:
            raise InvalidDescriptionError("Task description cannot be blank.")

        self.description = cleaned_description

        if not isinstance(self.status, TaskStatus):
            raise InvalidStatusError(
                "Task status must be a valid TaskStatus value."
            )