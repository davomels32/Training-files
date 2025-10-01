# Employee Record Program

employees = {}  # store employees as {name: {"role": ..., "salary": ...}}

while True:
    print("\n--- Employee Record Program ---")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Exit")

    choice = input("Pick a choice: ")

    if choice == "1":
        name = input("Enter employee name: ")
        role = input("Enter employee role: ")
        salary = input("Enter employee salary: ")

        if name in employees:
            print("Employee already exists.")
        else:
            employees[name] = {"role": role, "salary": salary}
            print(f"✅ {name} added successfully!")

    elif choice == "2":
        if len(employees) == 0:
            print("No employees found.")
        else:
            print("\n--- Employee List ---")
            for name, details in employees.items():
                print(f"Name: {name}, Role: {details['role']}, Salary: {details['salary']}")

    elif choice == "3":
        if len(employees) == 0:
            print("No employees found.")
        else:
            search_name = input("Enter employee name to search: ")
            if search_name in employees:
                details = employees[search_name]
                print(f"Found → Name: {search_name}, Role: {details['role']}, Salary: {details['salary']}")
            else:
                print("Employee not found.")

    elif choice == "4":
        if len(employees) == 0:
            print("No employees to delete.")
        else:
            del_name = input("Enter employee name to delete: ")
            if del_name in employees:
                del employees[del_name]
                print(f"🗑 {del_name} has been deleted.")
            else:
                print("Employee not found.")

    elif choice == "5":
        print("👋 Exiting Employee Record Program. Goodbye!")
        break

    else:
        print("Invalid choice, please try again.")
