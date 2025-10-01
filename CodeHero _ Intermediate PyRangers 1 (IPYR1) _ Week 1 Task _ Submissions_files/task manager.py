tasks = []

while True:
    print("\nTask Manager Application")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        title = input("Enter the task title: ")
        due_date = input("Enter the due date (YYYY-MM-DD): ")
        status = input("Enter the task status (Pending/Completed, default is 'Pending'): ")
        task = {"title": title, "due_date": due_date, "status": status}
        tasks.append(task)
        print("Task added successfully.")

    elif choice == "2":
        if not tasks:
            print("No tasks found.")
        else:
            print("\nYour Tasks:", tasks)


    elif choice == "3":
        if not tasks:
            print("No tasks to delete.")
        else:
            delete_title = input("Enter the title of the task to delete: ")
            if delete_title.lower()== tasks:
                    tasks.remove (delete_title)
                    print("Task deleted successfully.")
                    break
            else:
                print("No matching task found.")

    elif choice == "4":
        print("Exiting the application. Goodbye.")
        break

    else:
        print("Invalid choice. Please choose a valid option.")
