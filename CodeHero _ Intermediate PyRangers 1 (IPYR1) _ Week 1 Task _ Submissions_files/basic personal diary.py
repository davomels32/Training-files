diary_entries = []

# Introduction to Python
while True:
    print("This is the list of menu of my diary program, select from the possible")
    print("Personal Diary App")
    print("1. Add Journal Entry")
    print("2. View Entries")
    print("3. Delete Entry")
    print("4. Quit")
    choice = input("Choose an option: ")

    if choice == '1':
        # Add Journal Entry
        date = input("Enter the date (YYYY-MM-DD): ")
        title = input("Enter the title of your entry: ")
        content = input("Enter the content of your entry: ")
        entry = {'date': date, 'title': title, 'content': content}
        diary_entries.append(entry)
        print("Journal entry added successfully!\n")

    elif choice == '2':
        # View Entries
        if len(diary_entries) == 0:
            print("No entries found.\n")
        else:
            print("Diary Entries:", diary_entries)


    elif choice == '3':
        # Delete Entry
        if len(diary_entries) == 0:
            print("No entries to delete.\n")
        else:
            delete_criteria = input("Enter the date or title of the entry to delete: ")
            if len(diary_entries) > 0 and (
                    diary_entries[0]['date'] == delete_criteria or diary_entries[0]['title'] == delete_criteria):
                diary_entries.pop(0)
                print("Entry deleted successfully!\n")
            elif len(diary_entries) > 1 and (
                    diary_entries[1]['date'] == delete_criteria or diary_entries[1]['title'] == delete_criteria):
                diary_entries.pop(1)
                print("Entry deleted successfully!\n")
            elif len(diary_entries) > 2 and (
                    diary_entries[2]['date'] == delete_criteria or diary_entries[2]['title'] == delete_criteria):
                diary_entries.pop(2)
                print("Entry deleted successfully!\n")
            elif len(diary_entries) > 3 and (
                    diary_entries[3]['date'] == delete_criteria or diary_entries[3]['title'] == delete_criteria):
                diary_entries.pop(3)
                print("Entry deleted successfully!\n")
            elif len(diary_entries) > 4 and (
                    diary_entries[4]['date'] == delete_criteria or diary_entries[4]['title'] == delete_criteria):
                diary_entries.pop(4)
                print("Entry deleted successfully!\n")
            else:
                print("No matching entry found.\n")

    elif choice == '4':
        # Quit
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please try again.\n")
