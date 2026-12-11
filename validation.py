"""Validation functions for task input."""
from datetime import datetime


def validate_task_title(title):
    """Validate a task title. Raises ValueError on invalid input."""
    if not isinstance(title, str):
        raise ValueError("Title must be a string.")
    title = title.strip()
    if len(title) < 3:
        raise ValueError("Title must be at least 3 characters long.")
    if len(title) > 100:
        raise ValueError("Title cannot exceed 100 characters.")
    return True


def validate_task_description(description):
    """Validate a task description. Raises ValueError on invalid input."""
    if not isinstance(description, str):
        raise ValueError("Description must be a string.")
    description = description.strip()
    if not description:
        raise ValueError("Description cannot be empty.")
    if len(description) > 500:
        raise ValueError("Description cannot exceed 500 characters.")
    return True


def validate_due_date(due_date):
    """Validate a due date in YYYY-MM-DD format. Raises ValueError."""
    if not isinstance(due_date, str):
        raise ValueError("Due date must be a string.")
    due_date = due_date.strip()
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format (e.g., 2024-06-26).")
    return True