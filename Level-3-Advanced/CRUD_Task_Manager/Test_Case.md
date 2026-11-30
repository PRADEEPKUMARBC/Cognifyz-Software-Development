# Test Cases – Task Management System

## 1. Introduction

This document contains test cases for verifying the functionality of the Python Task Management System.

The application is tested to ensure that adding, viewing, updating, deleting, and saving tasks work as expected.

## 2. Test Environment

| Component | Details |
|---|---|
| Programming Language | Python 3 |
| Operating System | Windows |
| Storage | JSON Text File |
| Testing Type | Manual Testing |
| Application Type | Command-Line Application |

## 3. Test Cases

### TC01 – Add a New Task

**Objective:** Verify that a user can successfully add a new task.

| Test Input | Expected Result |
|---|---|
| Title: Learn Python | Task should be added |
| Description: Practice Python basics | Description should be saved |

**Expected Output:**

```text
Task added successfully!
```

**Status:** Pass / Fail

---

### TC02 – Add a Task with an Empty Title

**Objective:** Verify that the application prevents empty task titles.

| Test Input | Expected Result |
|---|---|
| Title: Empty | Display an error message |

**Expected Output:**

```text
task title cannot be empty
```

**Status:** Pass / Fail

---

### TC03 – View All Tasks

**Objective:** Verify that all saved tasks are displayed correctly.

| Test Input | Expected Result |
|---|---|
| Select option 2 | Display all available tasks |

**Expected Output:**

```text
===== TASK LIST =====

Task_id: 1
Title: Learn Python
Description: Practice Python basics
Status: Pending...
```

**Status:** Pass / Fail

---

### TC04 – View Tasks When No Tasks Exist

**Objective:** Verify the application's behavior when the task list is empty.

| Test Input | Expected Result |
|---|---|
| Select option 2 with an empty task list | Display an appropriate message |

**Expected Output:**

```text
No tasks is availabel.
```

**Status:** Pass / Fail

---

### TC05 – Update an Existing Task

**Objective:** Verify that an existing task can be updated.

| Test Input | Expected Result |
|---|---|
| Task ID: 1 | Find the existing task |
| New Title: Complete Python Project | Update title |
| New Description: Finish the project | Update description |
| Status: yes | Mark task as completed |

**Expected Output:**

```text
Task updated successfully.
```

**Status:** Pass / Fail

---

### TC06 – Update a Non-Existing Task

**Objective:** Verify that the application handles an invalid task ID.

| Test Input | Expected Result |
|---|---|
| Task ID: 100 | Display task not found message |

**Expected Output:**

```text
Task is not found.
```

**Status:** Pass / Fail

---

### TC07 – Update Task with Invalid Completion Status

**Objective:** Verify that invalid completion status values are rejected.

| Test Input | Expected Result |
|---|---|
| Status: maybe | Display an invalid status message |

**Expected Output:**

```text
Invalid status! Use yes or no
```

**Status:** Pass / Fail

---

### TC08 – Delete an Existing Task

**Objective:** Verify that an existing task can be deleted.

| Test Input | Expected Result |
|---|---|
| Task ID: 1 | Delete the corresponding task |

**Expected Output:**

```text
Task Deleted successfully
```

**Status:** Pass / Fail

---

### TC09 – Delete a Non-Existing Task

**Objective:** Verify that the application handles deletion of an unavailable task.

| Test Input | Expected Result |
|---|---|
| Task ID: 100 | Display task not found message |

**Expected Output:**

```text
Task is not found!
```

**Status:** Pass / Fail

---

### TC10 – Save Tasks and Restart Application

**Objective:** Verify that tasks remain available after restarting the application.

**Test Steps:**

1. Add a new task.
2. Exit the application.
3. Restart the application.
4. Select the View Task option.

**Expected Result:**

Previously saved tasks should be loaded from `tasks.txt`.

**Expected Output:**

```text
Previous tasks loaded successfully.
```

**Status:** Pass / Fail

---

### TC11 – Select an Invalid Menu Option

**Objective:** Verify that the application handles invalid menu selections.

| Test Input | Expected Result |
|---|---|
| Option: 10 | Display an invalid option message |

**Expected Output:**

```text
Invalid option! Select between 1 to 5
```

**Status:** Pass / Fail

---

### TC12 – Exit the Application

**Objective:** Verify that the application closes successfully.

| Test Input | Expected Result |
|---|---|
| Option: 5 | Save tasks and exit |

**Expected Output:**

```text
Application is closed successfully.
```

**Status:** Pass / Fail

---

## 4. Test Summary

| Test Case | Functionality | Expected Status |
|---|---|---|
| TC01 | Add Task | Pass |
| TC02 | Empty Title Validation | Pass |
| TC03 | View Tasks | Pass |
| TC04 | Empty Task List | Pass |
| TC05 | Update Task | Pass |
| TC06 | Invalid Task ID | Pass |
| TC07 | Invalid Completion Status | Pass |
| TC08 | Delete Task | Pass |
| TC09 | Delete Non-Existing Task | Pass |
| TC10 | Persistent Storage | Pass |
| TC11 | Invalid Menu Option | Pass |
| TC12 | Exit Application | Pass |

**Note:** The statuses above are expected results, not verified execution results. Update them after actually running each test case.

## 5. Conclusion

The test cases cover the main functionalities of the Task Management System, including CRUD operations, input validation, exception handling, and persistent storage.

Successful execution of these test cases helps ensure that the application works correctly under normal and invalid input conditions.
