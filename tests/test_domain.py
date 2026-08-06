"""Tests for task manager domain models."""

import pytest

from task_manager.domain import Task, TaskStatus
from task_manager.errors import (
    InvalidDescriptionError,
    InvalidStatusError,
    InvalidTaskIdError,
)


def test_task_defaults_to_not_started():
    task = Task(id=1, description="Write tests")

    assert task.status is TaskStatus.NOT_STARTED


def test_task_trims_description_whitespace():
    task = Task(id=1, description="  Review architecture  ")

    assert task.description == "Review architecture"


def test_task_rejects_whitespace_only_description():
    with pytest.raises(InvalidDescriptionError):
        Task(id=1, description="    ")


@pytest.mark.parametrize("invalid_description", ["", None, 42])
def test_task_rejects_invalid_descriptions(invalid_description):
    with pytest.raises(InvalidDescriptionError):
        Task(id=1, description=invalid_description)


def test_task_rejects_zero_id():
    with pytest.raises(InvalidTaskIdError):
        Task(id=0, description="Write tests")


@pytest.mark.parametrize("invalid_id", [-1, "1", True, 1.5])
def test_task_rejects_invalid_ids(invalid_id):
    with pytest.raises(InvalidTaskIdError):
        Task(id=invalid_id, description="Write tests")


def test_task_rejects_string_status():
    with pytest.raises(InvalidStatusError):
        Task(id=1, description="Write tests", status="in_progress")


def test_task_accepts_in_progress_status():
    task = Task(
        id=1,
        description="Write tests",
        status=TaskStatus.IN_PROGRESS,
    )

    assert task.status is TaskStatus.IN_PROGRESS


def test_task_accepts_completed_status():
    task = Task(
        id=1,
        description="Write tests",
        status=TaskStatus.COMPLETED,
    )

    assert task.status is TaskStatus.COMPLETED


def test_task_preserves_valid_description():
    task = Task(id=1, description="Write repository tests")

    assert task.description == "Write repository tests"


def test_task_status_contains_exactly_three_values():
    statuses = {status.value for status in TaskStatus}

    assert statuses == {
        "not_started",
        "in_progress",
        "completed",
    }


def test_task_rejects_none_status():
    with pytest.raises(InvalidStatusError):
        Task(id=1, description="Writes task", status=None)