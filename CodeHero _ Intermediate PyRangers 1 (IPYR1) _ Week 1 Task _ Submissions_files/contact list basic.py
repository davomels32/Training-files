# Initialize an empty dictionary for contacts
contacts = {}
products = {
    "coke": 23,
    "chips" :56
}
while True:
    # Display the menu
    print("Contact List Program")
    print("Options:")
    print("1. Add Contact")
    print("2. Delete Contact")
    print("3. View Contacts")
    print("4. Exit")
    print(" Display Product list")
    print(products)

    # Prompt user for an action
    choice = input("Enter your choice (1-4): ")

    if choice == "1":  # Add Contact
        name = input("Enter contact name: ")
        number = input("Enter contact number: ")
        if name in contacts:
            print("Contact already exists.")
        else:
            contacts[name] = number
            print(f"Contact '{name}' added successfully.")
    elif choice == "2":  # Delete Contact
        name = input("Enter the name of the contact to delete: ")
        if name in contacts:
            del contacts[name]
            print(f"Contact '{name}' deleted successfully.")
        else:
            print("Contact not found.")
    elif choice == "3":  # View Contacts
        if not contacts:
            print("No contacts available.")
        else:
            print("Contact List:", contacts)
        ''' for name, number in contacts.items():
                print(f"Name: {name}, Number: {number}")
'''
    elif choice == "4":  # Exit
        print("Exiting program.")

    elif choice == "5":  # View Total Spent
        total_spent = sum(products[product] * quantity for product, quantity in cart.items())
        print(f"Total amount spent: ${total_spent:.2f}")
    else:
        print("Invalid choice. Please select a valid option.")
