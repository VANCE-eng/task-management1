"""Entry point for the task management system."""
from task_manager import task_utils


def display_menu():
    print("\n===== Task Manager =====")
    print("1. Add Task")
    print("2. Mark Task as Complete")
    print("3. View Pending Tasks")
    print("4. Track Progress")
    print("5. View All Tasks")
    print("6. Exit")


def handle_add_task():
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")
    success, message = task_utils.add_task(title, description, due_date)
    print(("[OK] " if success else "[ERROR] ") + message)


def handle_mark_complete():
    title = input("Enter the title of the task to mark complete: ")
    success, message = task_utils.mark_task_as_complete(title)
    print(("[OK] " if success else "[ERROR] ") + message)


def handle_view_pending():
    pending = task_utils.view_pending_tasks()
    if not pending:
        print("No pending tasks.")
        return
    print("\nPending Tasks:")
    for i, task in enumerate(pending, 1):
        print(f"{i}. {task['title']} — due {task['due_date']}")
        print(f"   {task['description']}")


def handle_progress():
    progress = task_utils.calculate_progress()
    print("\nProgress Report:")
    print(f"  Total tasks:     {progress['total']}")
    print(f"  Completed tasks: {progress['completed']}")
    print(f"  Pending tasks:   {progress['pending']}")
    print(f"  Progress:        {progress['percentage']}%")


def handle_view_all():
    if not task_utils.tasks:
        print("No tasks available.")
        return
    print("\nAll Tasks:")
    for i, task in enumerate(task_utils.tasks, 1):
        status = "✓" if task["completed"] else "✗"
        print(f"{i}. [{status}] {task['title']} — due {task['due_date']}")
        print(f"   {task['description']}")


def main():
    actions = {
        "1": handle_add_task,
        "2": handle_mark_complete,
        "3": handle_view_pending,
        "4": handle_progress,
        "5": handle_view_all,
    }

    while True:
        display_menu()
        choice = input("Choose an option (1-6): ").strip()

        if choice == "6":
            print("Goodbye!")
            break
        elif choice in actions:
            actions[choice]()
        else:
            print("[ERROR] Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()