import json
import os

TASKS_FILE = 'tasks.json'

def load_tasks():
    """Load tasks from JSON file."""
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to JSON file."""
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=4)

def add_task(description):
    """Add a new task."""
    tasks = load_tasks()
    task_id = len(tasks) + 1
    task = {'id': task_id, 'description': description, 'done': False}
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{description}' added with ID {task_id}.")

def delete_task(task_id):
    """Delete a task by ID."""
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print(f"Task {task_id} deleted.")
            return
    print(f"Task {task_id} not found.")

def mark_done(task_id):
    """Mark a task as done."""
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['done'] = True
            save_tasks(tasks)
            print(f"Task {task_id} marked as done.")
            return
    print(f"Task {task_id} not found.")

def list_tasks():
    """List all tasks."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        status = "Done" if task['done'] else "Pending"
        print(f"{task['id']}. {task['description']} - {status}")

def main():
    """Main function to run the to-do list application."""
    print("Welcome to the To-Do List Application!")
    print("Commands: add <description>, delete <id>, mark <id>, list, exit")

    while True:
        command = input("Enter command: ").strip().split()
        if not command:
            continue
        cmd = command[0].lower()
        if cmd == 'exit':
            print("Goodbye!")
            break
        elif cmd == 'add' and len(command) > 1:
            description = ' '.join(command[1:])
            add_task(description)
        elif cmd == 'delete' and len(command) > 1:
            try:
                task_id = int(command[1])
                delete_task(task_id)
            except ValueError:
                print("Invalid task ID.")
        elif cmd == 'mark' and len(command) > 1:
            try:
                task_id = int(command[1])
                mark_done(task_id)
            except ValueError:
                print("Invalid task ID.")
        elif cmd == 'list':
            list_tasks()
        else:
            print("Invalid command. Use: add <description>, delete <id>, mark <id>, list, exit")

if __name__ == "__main__":
    main()
