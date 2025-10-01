# To-Do List Application (No loops)

todo_list = []

print("📋 Welcome to the To-Do List App!")

while True:
    print("\n==== TO-DO LIST MENU ====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Completed")
    print("5. Exit")

    choice = input("Choose an option (1-5): ").strip()

    if choice == "1":
        if len(todo_list) >= 3:
            print("⚠️ Task limit reached (3).")
        else:
            task = input("Enter the task: ").strip()
            if task:
                todo_list.append({"task": task, "completed": False})
                print("✅ Task added.")
            else:
                print("❌ Task cannot be empty.")

    elif choice == "2":
        print("\nYour Tasks:")
        if len(todo_list) == 0:
            print("📝 No tasks to display.")
        elif len(todo_list) == 1:
            status1 = "✅ Done" if todo_list[0]["completed"] else "❌ Not Done"
            print(f"1. {todo_list[0]['task']} - {status1}")
        elif len(todo_list) == 2:
            status1 = "✅ Done" if todo_list[0]["completed"] else "❌ Not Done"
            status2 = "✅ Done" if todo_list[1]["completed"] else "❌ Not Done"
            print(f"1. {todo_list[0]['task']} - {status1}")
            print(f"2. {todo_list[1]['task']} - {status2}")
        elif len(todo_list) == 3:
            status1 = "✅ Done" if todo_list[0]["completed"] else "❌ Not Done"
            status2 = "✅ Done" if todo_list[1]["completed"] else "❌ Not Done"
            status3 = "✅ Done" if todo_list[2]["completed"] else "❌ Not Done"
            print(f"1. {todo_list[0]['task']} - {status1}")
            print(f"2. {todo_list[1]['task']} - {status2}")
            print(f"3. {todo_list[2]['task']} - {status3}")

    elif choice == "3":
        print("Delete a Task:")
        if len(todo_list) == 0:
            print("❌ No tasks to delete.")
        else:
            if len(todo_list) >= 1:
                print("1. " + todo_list[0]["task"])
            if len(todo_list) >= 2:
                print("2. " + todo_list[1]["task"])
            if len(todo_list) >= 3:
                print("3. " + todo_list[2]["task"])
            index = input("Enter the task number to delete: ")
            if index in ["1", "2", "3"]:
                idx = int(index) - 1
                if idx < len(todo_list):
                    removed = todo_list.pop(idx)
                    print(f"🗑️ Deleted: {removed['task']}")
                else:
                    print("❌ Invalid task number.")
            else:
                print("❌ Invalid input.")

    elif choice == "4":
        print("Mark Task as Completed:")
        if len(todo_list) == 0:
            print("❌ No tasks to mark.")
        else:
            if len(todo_list) >= 1:
                print("1. " + todo_list[0]["task"])
            if len(todo_list) >= 2:
                print("2. " + todo_list[1]["task"])
            if len(todo_list) >= 3:
                print("3. " + todo_list[2]["task"])
            index = input("Enter the task number to mark complete: ")
            if index in ["1", "2", "3"]:
                idx = int(index) - 1
                if idx < len(todo_list):
                    todo_list[idx]["completed"] = True
                    print(f"✅ Marked as completed: {todo_list[idx]['task']}")
                else:
                    print("❌ Invalid task number.")
            else:
                print("❌ Invalid input.")

    elif choice == "5":
        print("👋 Goodbye!")
        break

    else:
        print("❌ Invalid option. Please choose between 1 and 5.")
