#!/usr/bin/env python3
"""
Task CLI - A command-line task management application.
Stores tasks in a JSON file.
"""

import json
import sys
import os
from datetime import datetime

DATA_FILE = "tasks.json"


def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def get_next_id(tasks):
    """Get the next available task ID."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(description):
    """Add a new task."""
    tasks = load_tasks()
    now = datetime.now().isoformat()
    task = {
        "id": get_next_id(tasks),
        "description": description,
        "status": "todo",
        "createdAt": now,
        "updatedAt": now
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task added successfully (ID: {task['id']})")


def update_task(task_id, description):
    """Update an existing task."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully")
            return
    print(f"Task with ID {task_id} not found")


def delete_task(task_id):
    """Delete a task."""
    tasks = load_tasks()
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(i)
            save_tasks(tasks)
            print(f"Task {task_id} deleted successfully")
            return
    print(f"Task with ID {task_id} not found")


def mark_in_progress(task_id):
    """Mark a task as in progress."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "in-progress"
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} marked as in-progress")
            return
    print(f"Task with ID {task_id} not found")


def mark_done(task_id):
    """Mark a task as done."""
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} marked as done")
            return
    print(f"Task with ID {task_id} not found")


def list_tasks(status_filter=None):
    """List all tasks, optionally filtered by status."""
    tasks = load_tasks()
    
    if status_filter:
        tasks = [task for task in tasks if task["status"] == status_filter]
    
    if not tasks:
        if status_filter:
            print(f"No tasks with status '{status_filter}'")
        else:
            print("No tasks found")
        return
    
    for task in tasks:
        print(f"ID: {task['id']} | Status: {task['status']} | Description: {task['description']} | Created: {task['createdAt']} | Updated: {task['updatedAt']}")


def print_usage():
    """Print usage information."""
    print("Usage:")
    print("  task-cli add <description>")
    print("  task-cli update <id> <description>")
    print("  task-cli delete <id>")
    print("  task-cli mark-in-progress <id>")
    print("  task-cli mark-done <id>")
    print("  task-cli list")
    print("  task-cli list done")
    print("  task-cli list todo")
    print("  task-cli list in-progress")


def main():
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Missing task description")
            print("Usage: task-cli add <description>")
            sys.exit(1)
        description = sys.argv[2]
        add_task(description)
    
    elif command == "update":
        if len(sys.argv) < 4:
            print("Error: Missing task ID or description")
            print("Usage: task-cli update <id> <description>")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: Task ID must be a number")
            sys.exit(1)
        description = sys.argv[3]
        update_task(task_id, description)
    
    elif command == "delete":
        if len(sys.argv) < 3:
            print("Error: Missing task ID")
            print("Usage: task-cli delete <id>")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: Task ID must be a number")
            sys.exit(1)
        delete_task(task_id)
    
    elif command == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Error: Missing task ID")
            print("Usage: task-cli mark-in-progress <id>")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: Task ID must be a number")
            sys.exit(1)
        mark_in_progress(task_id)
    
    elif command == "mark-done":
        if len(sys.argv) < 3:
            print("Error: Missing task ID")
            print("Usage: task-cli mark-done <id>")
            sys.exit(1)
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: Task ID must be a number")
            sys.exit(1)
        mark_done(task_id)
    
    elif command == "list":
        status_filter = None
        if len(sys.argv) >= 3:
            status_filter = sys.argv[2]
            if status_filter not in ["todo", "in-progress", "done"]:
                print(f"Error: Invalid status '{status_filter}'")
                print("Valid statuses: todo, in-progress, done")
                sys.exit(1)
        list_tasks(status_filter)
    
    else:
        print(f"Error: Unknown command '{command}'")
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()