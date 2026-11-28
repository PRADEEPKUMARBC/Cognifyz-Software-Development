import json
import os

FILE_NAME = "tasks.txt"

# Create a Task class
class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = False

# Save all tasks into the text file 
def save_tasks(tasks):
    try:
        data = []

        for task in tasks:
            data.append({
                "task_id": task.task_id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            })

        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)
        
    except OSError as error:
        print("File saving error:", error)

# Load tasks from the text file
def load_tasks():
    tasks = []

    if not os.path.exists(FILE_NAME):
        return tasks

    try:

        with open(FILE_NAME, "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Invalid File Format")

        for item in data:
            task = Task(
                item["task_id"],
                item["title"],
                item["description"]
            )

        task.completed = item["completed"]
        tasks.append(task)

        print("Previous tasks loaded successfully.")

    except (OSError, json.JSONDecodeError, 
            KeyError, TypeError, ValueError) as error:
    
        print("File handling error:", error)

    return tasks

# add new task
def add_task(tasks, next_id):
    title = input("Enter the title : ").strip()
    description = input("Enter the description : ").strip()

    if not title:
        print("task title cannot be empty")
        return next_id

    task = Task(next_id, title, description)
    tasks.append(task)

    save_tasks(tasks)

    print("Task added successfully!")

    return next_id + 1


# Display all tasks
def view_task(tasks):
    if not tasks:
        print("No tasks is availabel.")
        return

    print("\n ===== TASK LIST =====")

    for task in tasks:
        status = "Completed" if task.completed else "Pending..."

        print("\n Task_id:", task.task_id)
        print("\n Title:", task.title)
        print("\n Description:", task.description)
        print("\n Status:", status)

# Updating an existing task

def update_task(tasks):
    try:
        task_id = int(input("Enter a title ID to update: "))
    except ValueError:
        return

    for task in tasks:
        if task.task_id == task_id:
            new_title = input("Enter new title : ").strip()

            if not new_title:
                print("Title cannot be empty.")

            task.title = new_title
            task.description = input("Enter the new description: ").strip()

            status = input("Is task is completed(yes / no) : ").strip().lower()

            if status not in ("yes", "no"):
                print("Invalid status! Use yes or no : ")
                return

            task.completed = status == "yes"

            save_tasks(tasks)

            print("Task updated successfully.")
            return

        print("Task is not found.")

# Delete Task

def delete_task(tasks):
    try:
        task_id = (input("Enter a task_id to Delete : "))
    except ValueError:
        print("Please enter a Valid task ID!")
        return

    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)

            save_tasks(tasks)

            print("Task Deleted successfuly")
            return
    print("Task is not found!")


# Main application
def main():
    tasks = load_tasks()

    if tasks:
        next_id = max(task.task_id for task in tasks) + 1
    else:
        next_id = 1

    while True:
        print("\n ====== Task Management ===== ")
        print("1. Add Task")
        print("2. View Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Exit")

        option = int(input("Enter your choice : "))

        if option == 1:
            next_id = add_task(tasks, next_id)

        elif option == 2:
            view_task(tasks)

        elif option == 3:
            update_task(tasks)

        elif option == 4:
            delete_task(tasks)

        elif option == 5:
            save_tasks(tasks)
            print("Application is closed successfully.")
            break

        else:
            print("Invalid option! Select between 1 to 5")

if __name__ == "__main__":
    main()