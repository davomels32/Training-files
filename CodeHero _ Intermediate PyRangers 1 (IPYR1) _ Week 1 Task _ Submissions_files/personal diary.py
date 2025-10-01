# Personal Diary Application

diary = []  # Initialize the diary as an empty list

while True:
    # Display menu
    print("\nPersonal Diary App")
    print("1. Add Journal Entry")
    print("2. View Entries")
    print("3. Search Entries")
    print("4. Delete Entry")
    print("5. Quit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":  # Add Journal Entry
        date = input("Enter the date (YYYY-MM-DD): ")
        title = input("Enter the title: ")
        content = input("Write your entry: ")
        diary.append({"date": date, "title": title, "content": content})
        print("Entry added successfully!")

    elif choice == "2":  # View Entries
        if not diary:
            print("No entries found.")
        else:
            print("\nYour Journal Entries:")
            for entry in diary:
                print(f"Date: {entry['date']} - Title: {entry['title']}")

    elif choice == "3":  # Search Entries
        search_type = input("Search by (date/title): ").strip().lower()
        query = input("Enter your search query: ").strip()
        results = [
            entry for entry in diary
            if (search_type == "date" and entry["date"] == query) or
               (search_type == "title" and query.lower() in entry["title"].lower())
        ]
        if results:
            print("\nSearch Results:")
            for result in results:
                print(f"Date: {result['date']}\nTitle: {result['title']}\nContent: {result['content']}\n")
        else:
            print("No matching entries found.")

    elif choice == "4":  # Delete Entry
        search_type = input("Delete by (date/title): ").strip().lower()
        query = input("Enter your search query: ").strip()
        for entry in diary:
            if (search_type == "date" and entry["date"] == query) or \
               (search_type == "title" and query.lower() in entry["title"].lower()):
                diary.remove(entry)
                print("Entry deleted successfully!")
                break
        else:
            print("No matching entry found.")

    elif choice == "5":  # Quit
        print("Exiting the application. Goodbye!")
        break

    else:
        print("Invalid choice. Please choose a valid option.")
