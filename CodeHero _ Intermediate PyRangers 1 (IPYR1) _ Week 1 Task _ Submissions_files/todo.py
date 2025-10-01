# Initialize an empty to-do list
todo_list = []

while True:
    print("\nTo-Do List Manager:")
    print("1. Add Task")
    print("2. Delete Task")
    print("3. Display Tasks")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter the task: ")
        todo_list.append(task)
        print(f"Task '{task}' added.")
    elif choice == "2":
        if not todo_list:
            print("No tasks to delete.")
        else:
                        
            task_to_delete = input("Enter the exact task description to delete: ")
            if task_to_delete in todo_list:
                todo_list.remove(task_to_delete)
                print(f"Task '{task_to_delete}' deleted.")
            else:
                print("Task not found.")
    elif choice == "3":
        if not todo_list:
            print("No tasks in the to-do list.")
        else:
            index = 0
            while index < len(todo_list):
                print(f"{index + 1}. {todo_list[index]}")
                index += 1
    elif choice == "4":
        print("Exiting...")
        break
    else:
        print("Invalid choice! Please try again.")
