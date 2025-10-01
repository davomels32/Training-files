
diary =[]
def add_journal():
    date = input("Enter the date (YYYY-MM-DD): ")
    title = input("Enter the title: ")
    content = input("Write your entry: ")
    diaries = {"Date": date, "title": title, "content": content}
    diary.append(diaries)
    print("Entry added successfully.")

while True:
    print("\nPersonal diary app")
    print("1. Add Journal Entry")
    print("2. View Entries")
    print("3. Delete Entry")
    print("4. Quit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        add_journal()

    elif choice == "2":
        if not diary:
            print("No entries found.")
        else:
            print("\nYour Journal Entries:")
            print(diary)

    elif choice == "3":
        if not diary:
            print("No entries to delete.")
        else:
            delete_date = input("Enter the date of the entry to delete (YYYY-MM-DD): ")
            for entry in diary:
                if entry["date"] == delete_date:
                    diary.remove(entry)
                    print("Entry deleted successfully.")
                    break
            else:
                print("No matching entry found.")

    elif choice == "4":
        print("Exiting the application. Goodbye.")
        break

    else:
        print("Invalid choice. Please choose a valid option.")
