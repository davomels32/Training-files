#initialize

contacts = {} #Initialization

while True:
    print ("--- Welcome to God'swill Contact List-----")
    print("--------------------------------MENU LIST----------------------------------------")
    print ("1. Add contact")
    print ("2. View Contacts")
    print ("3. Search Contacts")
    print("4. Delete Contacts")
    print ("5. Exit")
    print (" ")
    print ("  ")
    users = input("Choose an option from the menu above, (1, 2, 3, 4, 5): ")

    if users == "1":
        name = input ("Enter new contact name: ")
        #test if user exist
        if name in contacts:
            print ("user already exist, please type in another name.")
        else: 
            phone = input("Enter phone number: ")
            contacts[name]=phone
            print(f"Contact {name} is added.")
    elif users == "2":
        if not contacts:
            print ("The contact List is empty")
        else:
            print(f"This is my contacts, {contacts}")
    elif users == "3":
        search = input("Enter a name you would like to search for: ").strip()
        if search in contacts:
            print(f" I have seen the name {search} this is it , {contacts[search]}")
        else:
            print (f"This name, {search}, is not found.")

    elif users == "4":
        deleted = input("Enter a name you would like to delete for: ").strip()
        if deleted in contacts:
            print(f" I have seen the name i want to delete, ")
            del contacts[deleted]
        else:
            print ("This name, {delete}, is not found.")
    elif users == "5":
        print("Existing program ................................")
        break
    else:
        print("please select options from 1 to 5")

