"""Validation functions for task input."""
from datetime import datetime


def validate_task_title(title):
    """Validate a task title.

    Returns:
        tuple: (is_valid: bool, error_message: str | None)
    """
    if not isinstance(title, str):
        return False, "Title must be a string."
    title = title.strip()
    if not title:
        return False, "Title cannot be empty."
    if len(title) < 3:
        return False, "Title must be at least 3 characters long."
    if len(title) > 100:
        return False, "Title cannot exceed 100 characters."
    return True, None


def validate_task_description(description):
    """Validate a task description.

    Returns:
        tuple: (is_valid: bool, error_message: str | None)
    """
    if not isinstance(description, str):
        return False, "Description must be a string."
    description = description.strip()
    if not description:
        return False, "Description cannot be empty."
    if len(description) > 500:
        return False, "Description cannot exceed 500 characters."
    return True, None


def validate_due_date(due_date):
    """Validate a due date in YYYY-MM-DD format.

    Returns:
        tuple: (is_valid: bool, error_message: str | None)
    """
    if not isinstance(due_date, str):
        return False, "Due date must be a string."
    due_date = due_date.strip()
    try:
        parsed = datetime.strptime(due_date, "%Y-%m-%d")
    except ValueError:
        return False, "Due date must be in YYYY-MM-DD format (e.g., 2024-06-26)."
    # Optional: allow past dates? Here we accept any valid date.
    return True, None