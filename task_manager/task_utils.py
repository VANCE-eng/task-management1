"""Utility functions for managing tasks."""
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# In-memory storage of tasks
tasks = []


def add_task(title, description, due_date):
    """Add a new task to the task list after validating inputs.

    Returns:
        tuple: (success: bool, message: str)
    """
    valid, err = validate_task_title(title)
    if not valid:
        return False, f"Invalid title: {err}"

    valid, err = validate_task_description(description)
    if not valid:
        return False, f"Invalid description: {err}"

    valid, err = validate_due_date(due_date)
    if not valid:
        return False, f"Invalid due date: {err}"

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    return True, f"Task '{task['title']}' added successfully."


def mark_task_as_complete(title):
    """Mark a task (matched by title) as complete.

    Returns:
        tuple: (success: bool, message: str)
    """
    if not tasks:
        return False, "No tasks available."

    title = title.strip().lower()
    for task in tasks:
        if task["title"].lower() == title:
            if task["completed"]:
                return False, f"Task '{task['title']}' is already completed."
            task["completed"] = True
            return True, f"Task '{task['title']}' marked as complete."
    return False, f"No task found with title '{title}'."


def view_pending_tasks():
    """Return a list of pending (not completed) tasks."""
    return [task for task in tasks if not task["completed"]]


def calculate_progress():
    """Calculate progress as a percentage of completed tasks.

    Returns:
        dict: {
            "total": int,
            "completed": int,
            "pending": int,
            "percentage": float,
        }
    """
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    pending = total - completed
    percentage = (completed / total * 100) if total else 0.0
    return {
        "total": total,
        "completed": completed,
        "pending": pending,
        "percentage": round(percentage, 2),
    }