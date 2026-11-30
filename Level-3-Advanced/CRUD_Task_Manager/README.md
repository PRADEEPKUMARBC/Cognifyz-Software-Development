# Task Management System (Python)

## Project Overview

The Task Management System is a simple command-line application developed using Python. It allows users to manage their daily tasks efficiently by adding, viewing, updating, and deleting tasks.

The application uses Object-Oriented Programming (OOP) concepts and JSON file handling to store tasks permanently. Even after closing and restarting the application, previously saved tasks can be loaded.

## Features

- **Add Task:** Create a new task with a title and description.
- **View Tasks:** Display all available tasks with their ID, title, description, and completion status.
- **Update Task:** Modify an existing task's title, description, and completion status.
- **Delete Task:** Remove a task using its unique task ID.
- **Persistent Storage:** Save tasks in a local `tasks.txt` file using JSON.
- **Input Validation:** Prevent empty task titles and handle invalid inputs.

## Technologies Used

- Python 3
- JSON
- OS module
- Object-Oriented Programming (OOP)
- File Handling

## Project Structure

```text
Task-Management-System/
│
├── task_manager.py
├── tasks.txt
├── README.md
└── test_case.md
```

**Note:** `tasks.txt` is automatically created when tasks are saved for the first time.

## Installation and Execution

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
```

### Step 2: Navigate to the Project Folder

```bash
cd Task-Management-System
```

### Step 3: Run the Application

```bash
python task_manager.py
```

## Application Menu

```text
====== Task Management =====

1. Add Task
2. View Task
3. Update Task
4. Delete Task
5. Exit

Enter your choice:
```

## Sample Output

### Adding a Task

```text
Enter your choice: 1
Enter the title: Complete Python Assignment
Enter the description: Finish all Python tasks

Task added successfully!
```

### Viewing Tasks

```text
===== TASK LIST =====

Task_id: 1
Title: Complete Python Assignment
Description: Finish all Python tasks
Status: Pending...
```

### Updating a Task

```text
Enter your choice: 3
Enter a title ID to update: 1

Enter new title: Complete Python Project
Enter the new description: Finish and test the project
Is task is completed (yes / no): yes

Task updated successfully.
```

### Deleting a Task

```text
Enter your choice: 4
Enter a task_id to Delete: 1

Task Deleted successfully
```

## Data Storage

Tasks are stored in `tasks.txt` in JSON format.

Example:

```json
[
    {
        "task_id": 1,
        "title": "Complete Python Assignment",
        "description": "Finish all Python tasks",
        "completed": false
    }
]
```

## Learning Outcomes

- Understanding Python classes and objects.
- Implementing CRUD operations.
- Working with JSON serialization and deserialization.
- Understanding file handling.
- Applying exception handling.
- Developing a menu-driven command-line application.

## Future Enhancements

- Add task search functionality.
- Add task deadlines and priorities.
- Display completed and pending tasks separately.
- Implement automated unit testing.
- Develop a graphical user interface.

## Author

**Pradeep Kumar**

Python Beginner Project – Task Management System
