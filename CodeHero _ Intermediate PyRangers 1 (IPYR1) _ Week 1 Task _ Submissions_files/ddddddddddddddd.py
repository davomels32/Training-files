# 🧑‍🎓 Student Record Manager 📚 (No Functions / No Loops)
'''
students = {}

print("🎓 Welcome to Student Record Manager 🎓")

while True:
    print("\nMAIN MENU")
    print("1. Add New Student Record")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student Record")
    print("5. Delete Student Record")
    print("6. Exit Program")

    choice = input("Enter your choice (1–6): ")

    # 1. Add Student
    if choice == "1":
        name = input("Enter student name: ").title()
        if name in students:
            print("❌ Student already exists.")
        else:
            age = input("Enter age: ")
            class_name = input("Enter class: ")
            score_type = input("Is score single or subject-wise? (single/subject): ").lower()
            
            if score_type == "subject":
                subject1 = input("Enter subject 1: ")
                score1 = input(f"Enter score for {subject1}: ")
                subject2 = input("Enter subject 2: ")
                score2 = input(f"Enter score for {subject2}: ")
                scores = {
                    subject1: score1,
                    subject2: score2
                }
            else:
                scores = input("Enter score: ")

            students[name] = {
                "age": age,
                "class": class_name,
                "scores": scores
            }
            print("✅ Student added successfully.")

    # 2. View All Students
    elif choice == "2":
        if students == {}:
            print("📭 No student records found.")
        else:
            print("📋 Student List:")
            for student in students:
                print("-", student)
            
            view_full = input("View full details? (yes/no): ").lower()
            if view_full == "yes":
                for student in students:
                    print(f"\nName: {student}")
                    print(f"  Age: {students[student]['age']}")
                    print(f"  Class: {students[student]['class']}")
                    print("  Scores:", students[student]["scores"])

    # 3. Search Student
    elif choice == "3":
        search_name = input("Enter name to search: ").title()
        if search_name in students:
            print(f"\nName: {search_name}")
            print(f"  Age: {students[search_name]['age']}")
            print(f"  Class: {students[search_name]['class']}")
            print("  Scores:", students[search_name]["scores"])
        else:
            print("❌ Student not found.")

    # 4. Update Student
    elif choice == "4":
        update_name = input("Enter student name to update: ").title()
        if update_name in students:
            print("What would you like to update?")
            print("1. Name")
            print("2. Age")
            print("3. Class")
            print("4. Scores")
            field = input("Enter choice (1-4): ")

            if field == "1":
                new_name = input("Enter new name: ").title()
                students[new_name] = students.pop(update_name)
                print("✅ Name updated.")
            elif field == "2":
                new_age = input("Enter new age: ")
                students[update_name]["age"] = new_age
                print("✅ Age updated.")
            elif field == "3":
                new_class = input("Enter new class: ")
                students[update_name]["class"] = new_class
                print("✅ Class updated.")
            elif field == "4":
                print("Updating scores...")
                score_type = input("Is score single or subject-wise? (single/subject): ").lower()
                if score_type == "subject":
                    subject1 = input("Enter subject 1: ")
                    score1 = input(f"Enter score for {subject1}: ")
                    subject2 = input("Enter subject 2: ")
                    score2 = input(f"Enter score for {subject2}: ")
                    scores = {
                        subject1: score1,
                        subject2: score2
                    }
                else:
                    scores = input("Enter score: ")
                students[update_name]["scores"] = scores
                print("✅ Scores updated.")
        else:
            print("❌ Student not found.")

    # 5. Delete Student
    elif choice == "5":
        delete_name = input("Enter name to delete: ").title()
        if delete_name in students:
            confirm = input(f"Are you sure you want to delete {delete_name}'s record? (yes/no): ").lower()
            if confirm == "yes":
                del students[delete_name]
                print("🗑️ Record deleted.")
            else:
                print("Deletion cancelled.")
        else:
            print("❌ Student not found.")

    # 6. Exit
    elif choice == "6":
        print("👋 Exiting Student Record Manager. Goodbye!")
        break

    else:
        print("❗ Invalid choice. Please select from 1 to 6.")
'''
students = {}

while True:
    print("\n--- Welcome to the Student Record Manager ---")
    print("-------------------- MENU --------------------")
    print("1. Add New Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Delete Student Record")
    print("5. Exit")
    print("")

    choice = input("Choose an option (1, 2, 3, 4, 5): ")

    if choice == "1":
        name = input("Enter student name: ").title()
        if name in students:
            print("❌ Student already exists.")
        else:
            age = input("Enter age: ")
            student_class = input("Enter class: ")

            subject1 = input("Enter subject 1: ").title()
            score1 = input(f"Enter score for {subject1}: ")

            subject2 = input("Enter subject 2: ").title()
            score2 = input(f"Enter score for {subject2}: ")

            scores = {subject1: score1, subject2: score2}

            students[name] = {
                "Age": age,
                "Class": student_class,
                "Scores": scores
            }
            print(f"✅ Student {name} added successfully.")

    elif choice == "2":
        if not students:
            print("📭 No student records found.")
        else:
            print("\n📋 All Student Records:")
            print(students)  # no for loop

    elif choice == "3":
        search = input("Enter student name to search: ").title()
        if search in students:
            print(f"\n✅ Found student: {search}")
            print(students[search])  # no loop
        else:
            print(f"❌ Student {search} not found.")

    elif choice == "4":
        delete = input("Enter student name to delete: ").title()
        if delete in students:
            confirm = input(f"Are you sure you want to delete {delete}? (yes/no): ").lower()
            if confirm == "yes":
                del students[delete]
                print(f"✅ Student {delete} deleted.")
            else:
                print("❌ Deletion cancelled.")
        else:
            print(f"❌ Student {delete} not found.")

    elif choice == "5":
        print("👋 Exiting program. Goodbye!")
        break
    else:
        print("⚠️ Please choose a valid option from 1 to 5.")
