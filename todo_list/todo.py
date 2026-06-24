import os

TASK_FILE = "tasks.txt"


def load_tasks():
    if not os.path.exists(TASK_FILE):
        return []

    with open(TASK_FILE, "r") as file:
        return [line.strip() for line in file.readlines()]


def save_tasks(tasks):
    with open(TASK_FILE, "w") as file:
        for task in tasks:
            file.write(task + "\n")


def view_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.\n")
        return

    print("\n===== TO-DO LIST =====")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()


def add_task(tasks):
    task = input("Enter task: ")
    tasks.append("[ ] " + task)
    save_tasks(tasks)
    print("Task added successfully!")


def complete_task(tasks):
    if not tasks:
        print("No tasks available!")
        return

    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to complete: "))

        if 1 <= task_num <= len(tasks):
            if tasks[task_num - 1].startswith("[✓]"):
                print("Task is already completed!")
            else:
                tasks[task_num - 1] = tasks[task_num - 1].replace("[ ]", "[✓]")
                save_tasks(tasks)
                print("Task completed successfully!")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def delete_task(tasks):
    if not tasks:
        print("No tasks available!")
        return

    view_tasks(tasks)

    try:
        task_num = int(input("Enter task number to delete: "))

        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Deleted: {removed_task}")
        else:
            print("Invalid task number!")

    except ValueError:
        print("Please enter a valid number!")


def main():
    tasks = load_tasks()

    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            complete_task(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()