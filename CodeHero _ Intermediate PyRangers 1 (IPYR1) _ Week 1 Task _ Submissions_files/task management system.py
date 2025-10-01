from datetime import datetime

# Global lists to store tasks
task_list = []
completed_tasks = []
overdue_tasks = []

def add_task():
    title = input("Enter a Task title")
    description = input("Enter task description: ")
    due_date_str = input("Enter due date (YYYY-MM-DD): ")
    priority = input("Enter priority (High/Medium/Low): ")
    try:
        due_date = datetime.strptime(due_date_str, "%Y-%m-%d")
        task = {
            'title': title,
            'description': description,
            'due_date': due_date,
            'priority': priority,
            'completed': False
        }
        task_list.append(task)
        print("Task added successfully.")
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")

def complete_task():
    description = input("Enter the description of the task to mark as completed: ")
    for task in task_list:
        if task['description'].lower() == description.lower() and not task['completed']:
            task['completed'] = True
            completed_tasks.append(task)
            task_list.remove(task)
            print(f"Task '{description}' marked as completed.")
            return
    print("Task not found or already completed.")

def check_overdue_tasks():
    today = datetime.now()
    for task in task_list[:]:
        if task['due_date'] < today and not task['completed']:
            overdue_tasks.append(task)
            task_list.remove(task)

def show_tasks():
    print("\n--- Current Tasks ---")
    if not task_list:
        print("No tasks found.")
    for task in task_list:
        print_task(task)

def show_completed_tasks():
    print("\n--- Completed Tasks ---")
    if not completed_tasks:
        print("No completed tasks.")
    for task in completed_tasks:
        print_task(task)

def show_overdue_tasks():
    print("\n--- Overdue Tasks ---")
    if not overdue_tasks:
        print("No overdue tasks.")
    for task in overdue_tasks:
        print_task(task)

def print_task(task):
    print(f"{task['description']} | Due: {task['due_date'].date()} | Priority: {task['priority']} | Completed: {task['completed']}")

def menu():
    while True:
        print("\n--- Task Manager Menu ---")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. Show Current Tasks")
        print("4. Show Completed Tasks")
        print("5. Show Overdue Tasks")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == '1':
            add_task()
        elif choice == '2':
            complete_task()
        elif choice == '3':
            check_overdue_tasks()
            show_tasks()
        elif choice == '4':
            show_completed_tasks()
        elif choice == '5':
            check_overdue_tasks()
            show_overdue_tasks()
        elif choice == '6':
            print("Exiting Task Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

# Run the menu
menu()
