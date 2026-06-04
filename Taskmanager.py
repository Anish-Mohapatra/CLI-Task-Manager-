"""
CLI Task Manager
================
A command-line to-do application that stores tasks persistently using JSON.
Features: Add, View, Complete, Delete, and Filter tasks.
"""

import json
import os
from datetime import datetime


# ---------- File Handling ----------

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file. Returns an empty list if file doesn't exist."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    """Save the tasks list to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=4)


# ---------- Core Functions ----------

def add_task(title, priority="medium"):
    """Add a new task with a title, priority, and timestamp."""
    tasks = load_tasks()
    task = {
        "id": len(tasks) + 1,
        "title": title,
        "priority": priority.lower(),
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"\n✅ Task added: [{task['id']}] {title} (Priority: {priority})")


def view_tasks(filter_by=None):
    """Display all tasks. Optionally filter by 'completed' or 'pending'."""
    tasks = load_tasks()

    if not tasks:
        print("\n📭 No tasks found. Add one with: add <task title>")
        return

    # Apply filter
    if filter_by == "completed":
        tasks = [t for t in tasks if t["completed"]]
    elif filter_by == "pending":
        tasks = [t for t in tasks if not t["completed"]]

    if not tasks:
        print(f"\n📭 No {filter_by} tasks found.")
        return

    print(f"\n{'─'*55}")
    print(f"  {'ID':<5} {'Status':<10} {'Priority':<10} {'Title'}")
    print(f"{'─'*55}")

    priority_order = {"high": 0, "medium": 1, "low": 2}
    tasks_sorted = sorted(tasks, key=lambda t: priority_order.get(t["priority"], 1))

    for task in tasks_sorted:
        status = "✅ Done " if task["completed"] else "🔲 Pending"
        priority_icon = {"high": "🔴", "medium": "🟡", "low": "🟢"}.get(task["priority"], "🟡")
        print(f"  {task['id']:<5} {status:<10} {priority_icon} {task['priority']:<8} {task['title']}")

    print(f"{'─'*55}")
    print(f"  Total: {len(tasks)} task(s)\n")


def complete_task(task_id):
    """Mark a task as completed by its ID."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print(f"\n⚠️  Task [{task_id}] is already marked as completed.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print(f"\n🎉 Task [{task_id}] marked as complete: {task['title']}")
            return
    print(f"\n❌ Task [{task_id}] not found.")


def delete_task(task_id):
    """Delete a task by its ID."""
    tasks = load_tasks()
    new_tasks = [t for t in tasks if t["id"] != task_id]

    if len(new_tasks) == len(tasks):
        print(f"\n❌ Task [{task_id}] not found.")
        return

    # Re-index IDs after deletion
    for i, task in enumerate(new_tasks, start=1):
        task["id"] = i

    save_tasks(new_tasks)
    print(f"\n🗑️  Task [{task_id}] deleted successfully.")


def clear_completed():
    """Remove all completed tasks."""
    tasks = load_tasks()
    pending = [t for t in tasks if not t["completed"]]
    removed = len(tasks) - len(pending)

    if removed == 0:
        print("\n⚠️  No completed tasks to clear.")
        return

    # Re-index
    for i, task in enumerate(pending, start=1):
        task["id"] = i

    save_tasks(pending)
    print(f"\n🧹 Cleared {removed} completed task(s).")


def show_help():
    """Display available commands."""
    help_text = """
╔══════════════════════════════════════════════════════╗
║              CLI Task Manager - Help                 ║
╠══════════════════════════════════════════════════════╣
║  add <title> [priority]  - Add task (high/medium/low)║
║  view                    - View all tasks            ║
║  view pending            - View only pending tasks   ║
║  view completed          - View only completed tasks ║
║  done <id>               - Mark task as complete     ║
║  delete <id>             - Delete a task             ║
║  clear                   - Remove all completed tasks║
║  help                    - Show this help menu       ║
║  quit / exit             - Exit the app              ║
╚══════════════════════════════════════════════════════╝
    """
    print(help_text)


# ---------- Main Loop ----------

def main():
    print("\n📋 Welcome to CLI Task Manager!")
    print("Type 'help' to see available commands.\n")

    while True:
        try:
            user_input = input("task-manager> ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n👋 Goodbye!")
            break

        if not user_input:
            continue

        parts = user_input.split()
        command = parts[0].lower()

        if command in ("quit", "exit"):
            print("\n👋 Goodbye!")
            break

        elif command == "help":
            show_help()

        elif command == "add":
            if len(parts) < 2:
                print("\n⚠️  Usage: add <task title> [priority: high/medium/low]")
                continue
            # Check if last word is a priority
            if parts[-1].lower() in ("high", "medium", "low") and len(parts) > 2:
                priority = parts[-1]
                title = " ".join(parts[1:-1])
            else:
                priority = "medium"
                title = " ".join(parts[1:])
            add_task(title, priority)

        elif command == "view":
            filter_by = parts[1].lower() if len(parts) > 1 else None
            view_tasks(filter_by)

        elif command == "done":
            if len(parts) < 2 or not parts[1].isdigit():
                print("\n⚠️  Usage: done <task id>")
                continue
            complete_task(int(parts[1]))

        elif command == "delete":
            if len(parts) < 2 or not parts[1].isdigit():
                print("\n⚠️  Usage: delete <task id>")
                continue
            delete_task(int(parts[1]))

        elif command == "clear":
            clear_completed()

        else:
            print(f"\n❓ Unknown command: '{command}'. Type 'help' for available commands.")


if __name__ == "__main__":
    main()