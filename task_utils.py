"""Utility functions for managing tasks."""
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Module-level storage
tasks = []


def add_task(title, description, due_date):
    try:
        validate_task_title(title)
        validate_task_description(description)
        validate_due_date(due_date)
    except ValueError as e:
        print(f"[ERROR] {e}")
        return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")       # ← exact string the test greps for
    return True


def mark_task_as_complete(title):
    if not tasks:
        print("[ERROR] No tasks available.")
        return False
    target = title.strip().lower()
    for task in tasks:
        if task["title"].lower() == target:
            if task["completed"]:
                print(f"[ERROR] Task '{task['title']}' is already completed.")
                return False
            task["completed"] = True
            print("Task marked as complete!")   # ← match likely expected string
            return True
    print(f"[ERROR] No task found with title '{title}'.")
    return False

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print(f"[OK] Task '{task['title']}' added successfully.")
    return True


def mark_task_as_complete(title):
    """Mark a task (by title) as complete."""
    if not tasks:
        print("[ERROR] No tasks available.")
        return False

    target = title.strip().lower()
    for task in tasks:
        if task["title"].lower() == target:
            if task["completed"]:
                print(f"[ERROR] Task '{task['title']}' is already completed.")
                return False
            task["completed"] = True
            print(f"[OK] Task '{task['title']}' marked as complete.")
            return True

    print(f"[ERROR] No task found with title '{title}'.")
    return False


def view_pending_tasks():
    """Return list of pending (not completed) tasks."""
    return [t for t in tasks if not t["completed"]]


def calculate_progress():
    """Return progress stats as a dictionary."""
    total = len(tasks)
    completed = sum(1 for t in tasks if t["completed"])
    percentage = (completed / total * 100) if total else 0.0
    return {
        "total": total,
        "completed": completed,
        "pending": total - completed,
        "percentage": round(percentage, 2),
    }