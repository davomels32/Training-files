def add_contact(contact_list, name, number):
    contact_list[name] = number
    print("Contact added successfully!")


def search_contact(contact_list, name):
    if name in contact_list:
        print("Name:", name)
        print("Number:", contact_list[name])
    else:
        print("Contact not found.")


def display_contacts(contact_list):
    if not contact_list:
        print("Contact list is empty.")
    else:
        print("Contacts:")
        for name, number in contact_list.items():
            print("Name:", name, "\tNumber:", number)


contacts = {}
while True:
    print("\n1. Add Contact")
    print("2. Search Contact")
    print("3. Display Contacts")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter contact name: ")
        number = input("Enter contact number: ")
        add_contact(contacts, name, number)
    elif choice == '2':
        name = input("Enter name to search: ")
        search_contact(contacts, name)
    elif choice == '3':
        display_contacts(contacts)
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
