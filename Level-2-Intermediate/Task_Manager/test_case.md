# Task Management System – Test Cases

## 1. Testing Objective

The objective of testing is to verify that all four CRUD operations work correctly and that the application handles different user inputs.

## 2. Test Cases

| Test ID | Test Scenario | Input / Action | Expected Result |
|---|---|---|---|
| TC01 | Add a new task | Enter a valid title and description | Task should be added successfully |
| TC02 | Add an empty title | Leave title empty | Display task title is empty |
| TC03 | View tasks | Select option 2 after adding a task | Task details should be displayed |
| TC04 | View empty task list | Select option 2 without adding tasks | Display no tasks available |
| TC05 | Add multiple tasks | Add three different tasks | All tasks should be stored |
| TC06 | Update task title | Enter an existing task ID and new title | Task title should be updated |
| TC07 | Update task description | Enter an existing task ID and new description | Description should be updated |
| TC08 | Mark task completed | Enter yes when updating status | Status should become completed |
| TC09 | Mark task pending | Enter no when updating status | Status should become pending |
| TC10 | Update invalid task ID | Enter a nonexistent task ID | Display task not found |
| TC11 | Delete existing task | Enter an existing task ID | Task should be deleted |
| TC12 | Delete invalid task ID | Enter a nonexistent task ID | Display task ID not found |
| TC13 | Delete from empty list | Select delete without adding tasks | Display no tasks available |
| TC14 | Invalid menu option | Enter an option outside 1–5 | Display invalid choice |
| TC15 | Exit application | Select option 5 | Application should terminate |

## 3. Manual Testing Checklist

- [ ] Add a task successfully.
- [ ] Try adding a task with an empty title.
- [ ] Add multiple tasks.
- [ ] View all tasks.
- [ ] Update a task title.
- [ ] Update a task description.
- [ ] Mark a task as completed.
- [ ] Mark a task as pending.
- [ ] Try updating an invalid task ID.
- [ ] Delete an existing task.
- [ ] Try deleting an invalid task ID.
- [ ] View tasks after deletion.
- [ ] Test an invalid menu option.
- [ ] Exit the application.

## 4. Test Results

Update the status after actually executing each test.

| Test ID | Actual Result | Status |
|---|---|---|
| TC01 | | Not Tested |
| TC02 | | Not Tested |
| TC03 | | Not Tested |
| TC04 | | Not Tested |
| TC05 | | Not Tested |
| TC06 | | Not Tested |
| TC07 | | Not Tested |
| TC08 | | Not Tested |
| TC09 | | Not Tested |
| TC10 | | Not Tested |
| TC11 | | Not Tested |
| TC12 | | Not Tested |
| TC13 | | Not Tested |
| TC14 | | Not Tested |
| TC15 | | Not Tested |

## 5. Known Limitations

1. Tasks are stored only in memory.
2. Tasks are not saved permanently after exiting.
3. Entering non-numeric values for task IDs or menu choices can cause a ValueError.
4. The application does not currently have a graphical user interface.

## 6. Conclusion

Manual testing helps verify the Create, Read, Update, and Delete operations of the Task Management System.

The test cases cover normal operations, empty task lists, invalid task IDs, and different task completion statuses.