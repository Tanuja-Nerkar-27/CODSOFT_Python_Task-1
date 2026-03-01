# Advanced To-Do List Application

import json
import os

FILE_NAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

# Display all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks available.")
        return

    print("\nTask List:")
    for task in tasks:
        print(f"""
ID: {task['id']}
Title: {task['title']}
Description: {task['description']}
Priority: {task['priority']}
Status: {task['status']}
---------------------------""")

# Add new task
def add_task(tasks):
    task_id = len(tasks) + 1
    title = input("Enter task title: ")
    description = input("Enter task description: ")
    priority = input("Enter priority (High/Medium/Low): ")
    
    task = {
        "id": task_id,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "Pending"
    }

    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully.")

# Update task
def update_task(tasks):
    task_id = int(input("Enter task ID to update: "))
    
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = input("Enter new title: ")
            task["description"] = input("Enter new description: ")
            task["priority"] = input("Enter new priority: ")
            save_tasks(tasks)
            print("Task updated successfully.")
            return

    print("Task not found.")

# Mark task as completed
def mark_completed(tasks):
    task_id = int(input("Enter task ID to mark as completed: "))
    
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "Completed"
            save_tasks(tasks)
            print("Task marked as completed.")
            return

    print("Task not found.")

# Delete task
def delete_task(tasks):
    task_id = int(input("Enter task ID to delete: "))
    
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted successfully.")
            return

    print("Task not found.")

# Main program
def main():
    tasks = load_tasks()

    while True:
        print("""
-------- TO-DO LIST MENU --------
1. Add Task
2. View Tasks
3. Update Task
4. Mark Task as Completed
5. Delete Task
6. Exit
----------------------------------
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            mark_completed(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("Exiting To-Do List.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()