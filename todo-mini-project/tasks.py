
tasks = []


def next_id():
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def read_task_id(prompt):
    text = input(prompt).strip()
    try:
        return int(text)
    except ValueError:
        print("Invalid ID. Please enter a number.")
        return None


def add_task():
    name = input("Task name: ").strip()
    if not name:
        print("Task name cannot be empty.")
        return

    description = input("Task description: ").strip()
    task = {
        "id": next_id(),
        "name": name,
        "description": description,
        "status": "Pending",
    }
    tasks.append(task)
    print(f"Task added with ID {task['id']}.")


def view_tasks():
    if not tasks:
        print("No tasks found.")
        return

    print("\n--- Task List ---")
    for task in tasks:
        print(f"[{task['id']}] {task['name']} - {task['status']}")
        if task["description"]:
            print(f"     {task['description']}")
    print()


def update_task():
    if not tasks:
        print("No tasks to update.")
        return

    task_id = read_task_id("Enter task ID to update: ")
    if task_id is None:
        return

    task = find_task(task_id)
    if task is None:
        print("Task not found.")
        return

    name = input(f"New name (leave blank to keep '{task['name']}'): ").strip()
    description = input("New description (leave blank to keep current): ").strip()
    if name:
        task["name"] = name
    if description:
        task["description"] = description
    print("Task updated.")


def delete_task():
    if not tasks:
        print("No tasks to delete.")
        return

    task_id = read_task_id("Enter task ID to delete: ")
    if task_id is None:
        return

    task = find_task(task_id)
    if task is None:
        print("Task not found.")
        return

    tasks.remove(task)
    print("Task deleted.")


def toggle_status():
    if not tasks:
        print("No tasks available.")
        return

    task_id = read_task_id("Enter task ID to mark complete/pending: ")
    if task_id is None:
        return

    task = find_task(task_id)
    if task is None:
        print("Task not found.")
        return

    if task["status"] == "Pending":
        task["status"] = "Completed"
    else:
        task["status"] = "Pending"
    print(f"Task marked as {task['status']}.")


def search_tasks():
    keyword = input("Enter name to search: ").strip().lower()
    if not keyword:
        print("Please enter a search term.")
        return

    results = [task for task in tasks if keyword in task["name"].lower()]
    if not results:
        print("No matching tasks found.")
        return

    print(f"\nFound {len(results)} task(s):")
    for task in results:
        print(f"[{task['id']}] {task['name']} - {task['status']}")
    print()


def show_menu():
    print("===== TODO APP =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Update task")
    print("4. Delete task")
    print("5. Mark task complete/pending")
    print("6. Search tasks")
    print("7. Exit")
