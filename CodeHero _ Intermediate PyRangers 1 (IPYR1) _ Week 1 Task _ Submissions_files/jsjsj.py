#initialize


contact ={}
while True:
    print("Welcome to my Phone book")
    print("1. Add Contacts")
    print("2. View contact")
    print("3. delete Contact")
    print("4. Search contact")
    print("5. Exit")

    choice = input("Enter your choice from 1 to 5")

    if choice == "1":
        name = input("Enter contact name:")
        if name in contact:
            print("Contact already exist")
        else:
            phone = input("Enter phone number: ")
            contact[name] = phone
            print(f"{name} has been saved")

    elif choice == "2":
        for name, phone in contact.items():
            print(f"{name}: {phone}")

    elif choice == "3":
        delete = input("Enter the contact you want to delete: ")
        if delete in contact:
            print(f"{delete} is found")
            del contact[delete]
            print(f"{delete} has been deleted")
        else:
            print("Contact not found")

    elif choice == "4":
        search = input("Enter the contact you want to delete: ")
        if search in contact:
            print(f"{search} is found : {contact[search]}")

        else:
            print("Contact not found")

    elif choice == "5":
        print("Bye....")
        break

    else:
        print ("invalid selection please select a menu from 1 to 5")