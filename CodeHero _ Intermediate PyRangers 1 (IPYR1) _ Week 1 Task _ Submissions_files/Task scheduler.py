import datetime


def add_task(tasks):
    task_name = input("Enter task name: ")
    deadline = input("Enter deadline (e.g., 'Tomorrow', 'Next Week'): ")
    tasks.append((task_name, deadline))
    print("Task added successfully!")


def list_tasks(tasks):
    if not tasks:
        print("No tasks added.")
    else:
        print("Tasks:")
        for task_name, deadline in tasks:
            print(f"{task_name} (Deadline: {deadline})")


def remind_upcoming_deadlines(tasks):
    if not tasks:
        print("No tasks added.")
    else:
        print("Your Tasks:")
        for task_name, deadline in tasks:
            print(f"- {task_name}: Due {deadline}")


def main():
    tasks = []
    while True:
        print("\nTask Scheduler Menu:")
        print("1. Add Task")
        print("2. List Tasks")
        print("3. Remind Upcoming Deadlines")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            list_tasks(tasks)
        elif choice == "3":
            remind_upcoming_deadlines(tasks)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
