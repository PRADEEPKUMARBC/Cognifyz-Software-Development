class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.completed = False

def add_task(tasks, Next_id):
    title = input("Enter the title for the task : ")
    description = input("Enter the description for the task : ")

    if title.strip() == "":
        print("task title is empty")
        return Next_id

    task = Task(Next_id, title, description)
    tasks.append(task)

    print("Task is added successfully")
    return Next_id + 1


def read_task(tasks):
    if len(tasks) == 0:
        print("There is no Tasks")
        return

    print("\n----------- YOUR TASKS ---------")

    for task in tasks:
        if task.completed:
            status = "completed"
        else:
            status = "Pending..."

    print("Task id : ", task.task_id)
    print("Title : ", task.title)
    print("Description : ", task.description)
    print("Status : ", status)
    print("------------------------")

    print("Task is read Successfully")

def update_task(tasks):
    task_id = int(input("Enter the task ID to update : "))

    for task in tasks:
        if task.task_id == task_id:
            print("Leave the field empty to keep its current value.")

            new_title = input("Enter the title for the task : ")
            new_description = input("Enter the description for the task : ")

            if new_title != "":
                task.title = new_title

            if new_description != "":
                task.description = new_description

            status = input("Is the task completed ?(yes/no) : ").strip().lower()

            if status == "yes":
                task.completed = True
            elif status == "no":
                task.completed = False

            print("Task updated successfully")
            return
    print("Task is not found.")

def delete_task(tasks):
    task_id = int(input("Enter the ID of task for delete."))

    for task in tasks:
        if task.task_id == task_id:
            tasks.remove(task)
            print("Task deleted successfully.")
            return

    print("Task ID is not found.")


def main():
    tasks = []
    next_id = 1

    while True:
        print("\n ================ ")
        print("TASK MANAGEMENT")
        print(" ================== ")
        print("1. Add Task.")
        print("2. View Task.")
        print("3. Update Task.")
        print("4. Delete Task.")
        print("5. Exit.")
        print("=====================")

        option = int(input("Enter your option : "))

        if option == 1:
            next_id = add_task(tasks, next_id)
        elif option == 2:
            read_task(tasks)
        elif option == 3:
            if len(tasks) == 0:
                print("No tasks available for the update.")
            else:
                update_task(tasks)
        elif option == 4:
            if len(tasks) == 0:
                print("No tasks is available for the dalete.")
            else:
                delete_task(tasks)
        elif option == 5:
            print("Thank you for your task manager.")
            break

        else:
            print("Invalid choice . please select 1 to 5.")

if __name__ == "__main__":
    main()