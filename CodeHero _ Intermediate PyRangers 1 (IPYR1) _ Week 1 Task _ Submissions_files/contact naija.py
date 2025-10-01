
c = {}
while True:
    print("\n--- Contact List Menu ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    user =input("Enter your option, it has to be between 1-5")

    if user == '1':
        name = input("Enter contact name: ")
        if name in c:
            print(f"Name - {name } already on contact list")
        else:
            phone = input("Enter a phone number: ")
            c[name] =  phone
            print(f"Contact {name} has been added")

    elif user == '2':
        for name, phone in c.items():
            print(f"Name: {name}, Phone: {phone}")

    elif user == "3":
        search = input("Enter the contact name you wish to find: ")
        if search in c:
            print(f"I found the contact you are looking for: {search} - {c[search]}")
        else:
            print(f"Contact {search} not found.")

    elif user == "4":
        delete = input("Enter the contact name you wish to delete: ")
        if delete in c:
            print(f"I found the contact you are looking for: {delete} - {c[delete]}")
            del c[delete]
            print(f"Contact {delete} deleted")
        else:
            print(f"Contact {delete} not found.")

    elif  user == "5":
        print("Bye.....")
        break
    else:
        print("Invalid option select a number from 1 - 5.")
