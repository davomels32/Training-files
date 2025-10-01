# Simple Contact List Program (No Functions)

contacts = {} #Initialization

while True:
    print("\n--- Contact List Menu ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Choose an option (1-5): ")

    if choice == "1":
        name = input("Enter contact name: ").strip()
        if name in contacts:
            print("Contact already exists.")
        else:
            phone = input("Enter phone number: ").strip()
            contacts[name] = phone
            print(f"Contact '{name}' added.")

    elif choice == "2":
        if not contacts:
            print("No contacts found.")
        else:
            print("\n--- Contact List ---")
            for name, phone in contacts.items():
                print(f"Name: {name}, Phone: {phone}")

    elif choice == "3":
        search_name = input("Enter name to search: ").strip()
        if search_name in contacts:
            print(f"Found: {search_name} - {contacts[search_name]}")
        else:
            print("Contact not found.")

    elif choice == "4":
        delete_name = input("Enter name to delete: ").strip()
        if delete_name in contacts:
            del contacts[delete_name]
            print(f"Contact '{delete_name}' deleted.")
        else:
            print("Contact not found.")

    elif choice == "5":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
