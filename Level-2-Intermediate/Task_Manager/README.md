# Task Management System

## 1. Project Overview

The Task Management System is a simple Python console-based application developed to manage daily tasks.

It allows users to create, view, update, and delete tasks using a menu-driven interface.

This project is developed as part of the Cognifyz Technologies Software Development Internship – Level 2, Task 3.

## 2. Objective

The main objective of this project is to understand and implement CRUD operations using Python classes and lists.

CRUD stands for:

- **Create:** Add a new task.
- **Read:** Display existing tasks.
- **Update:** Modify task details.
- **Delete:** Remove a task.

## 3. Features

- Add new tasks with a title and description.
- Display all available tasks.
- Update existing task details.
- Mark tasks as completed or pending.
- Delete tasks using their unique task ID.
- Display messages when tasks are unavailable.
- Provide a simple menu-driven interface.

## 4. Technologies Used

- Python 3
- Object-Oriented Programming
- Python Lists
- Conditional Statements
- Loops and Functions

## 5. Project Structure

```text
Task_Manager/
│
├── task_manager.py
├── README.md
└── test_case.md
```

## 6. How to Run the Project

**Step 1:** Open the Task_Manager folder in VS Code.

**Step 2:** Open the terminal.

**Step 3:** Run the following command:

```bash
python task_manager.py
```

**Step 4:** Select an option from the displayed menu.

## 7. Application Menu

```text
================
TASK MANAGEMENT
================
1. Add Task
2. View Task
3. Update Task
4. Delete Task
5. Exit
================
```

## 8. CRUD Operations

| Operation | Description | Function |
|---|---|---|
| Create | Add a new task | add_task() |
| Read | Display all tasks | read_task() |
| Update | Modify a task | update_task() |
| Delete | Remove a task | delete_task() |

## 9. Task Class

The application uses a Task class to store task information.

Each task contains:

- task_id: Unique identification number.
- title: Name of the task.
- description: Details about the task.
- completed: Completion status of the task.

## 10. Data Storage

Tasks are stored in a Python list while the application is running.

The application does not use a database or permanent file storage. Therefore, tasks are lost when the program exits.

## 11. Concepts Learned

- Creating classes and objects.
- Using constructors.
- Working with Python lists.
- Implementing CRUD operations.
- Using functions and loops.
- Applying conditional statements.
- Taking input from users.

## 12. Conclusion

This project provides practical experience in developing a console-based application using Python.

It helped me understand how to organize data using classes and lists and implement the four basic CRUD operations.