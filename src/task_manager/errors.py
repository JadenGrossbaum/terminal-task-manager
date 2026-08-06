"""Custom exceptions for the task manager domain."""


class TaskManagerError(Exception):
    """Base exception for expected task manager errors."""


class InvalidTaskIdError(TaskManagerError):
    """Raised when a task ID is not a positive integer."""


class InvalidDescriptionError(TaskManagerError):
    """Raised when a task description is invalid."""


class InvalidStatusError(TaskManagerError):
    """Raised when a task status is invalid."""