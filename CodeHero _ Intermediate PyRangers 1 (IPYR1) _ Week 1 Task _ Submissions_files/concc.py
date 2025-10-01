def add_contact(contacts):
    """Function to add a contact to the contacts list."""
    name = input("Enter the name: ")
    phone = input("Enter the phone number: ")
    email = input("Enter the email address: ")

    contact = {"Name": name, "Phone": phone, "Email": email}
    contacts.append(contact)
    print("Contact added!")

def view_contacts(contacts):
    """Function to view all contacts in the contacts list."""
    if not contacts:
        print("Your contact list is empty.")
    else:
        for idx, contact in enumerate(contacts, start=1):
            print(f"Contact {idx}: Name: {contact['Name']}, Phone: {contact['Phone']}, Email: {contact['Email']}")


def remove_contact(contacts):
    """Function to remove a contact from the contacts list."""
    if not contacts:
        print("Your contact list is empty.")
    else:
        name = input("Enter the name of the contact you want to remove: ")
        for contact in contacts:
            if contact["Name"] == name:
                contacts.remove(contact)
                print("Contact removed!")
                break
        else:
            print("Contact not found.")


def display_menu():
    """Function to display the menu."""
    print("Welcome to Your Contact List!")
    print("1. Add item to the list")
    print("2. View contacts in the list")
    print("3. Remove contact")
    print("4. Exit")


def main():
    """Main function to run the contact list program."""
    contacts = []
    while True:
        display_menu()
        choice = input("Enter your choice (1/2/3/4): ")
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            remove_contact(contacts)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
