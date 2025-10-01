FILENAME = "richard.txt"

def add_contact(name, number):
    """Add a contact by writing directly to the file."""
    with open(FILENAME, "a") as file:  # 'a' mode appends to the file
        file.write(f"{name}:{number}\n")
    print("Contact added successfully!")

def search_contact():
    """Search is not available since we're only writing to the file."""
    print("Search feature is disabled as we're only writing to the file.")

def display_contacts():
    """Display is not available since we're only writing to the file."""
    print("Display feature is disabled as we're only writing to the file.")

while True:
    print("\n1. Add Contact")
    print("2. Search Contact (Disabled)")
    print("3. Display Contacts (Disabled)")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
        name = input("Enter contact name: ")
        number = input("Enter contact number: ")
        add_contact(name, number)
    elif choice in ['2', '3']:
        print("This feature is disabled because we're only writing to the file.")
    elif choice == '4':
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
