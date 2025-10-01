name = input("Enter your name: ")


person_age = int(input("Enter your age: "))
if person_age >= 0 and person_age <=12:
    print("You are a child")
elif person_age >=13 and person_age <=19:
    print("You are a teenager")
elif person_age >=20 and person_age  <= 29:
    print("You are a young adult")
else:
    print("you are an adult")






'''#Electronic Voting system
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
    print("You have access now.")


else:
    print("You are not eligible to vote, please go home.")



#School Grading system

grade = float(input("Enter your grade: "))
if grade >=90:
    print(f"{name} got A")
elif grade >= 80:
    print(f"{name} got B")
elif grade >= 70:
    print(f"{name} got C")
else:
    print(f"{name} failed")

person_age = int(input("Enter your age: "))
if person_age >= 0 and person_age <=12:
    print("You are a child")
elif person_age >=13 and person_age <=19:
    print("You are a teenager")
elif person_age >=20 and person_age  <= 29:
    print("You are a young adult")
else:
    print("you are an adult")



from urllib.parse import parse_qs

#Logical conditions

#and, or, not
#If a year is a leap year or not
year = int (input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} is a leap year")
else:
    print(f"{year} is not a leap year")



#Contact list (Phone book program)
con = {}
while True:
    print("Welcome to my Phone book")
    print("1. Add Contacts")
    print("2. View contact")
    print("3. delete Contact")
    print("4. Search contact")
    print("5. Exit")

    choice = input("Select a choice from the menu above from 1 - 5: ")
    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        con[name] = phone
        print(f"{name} added")

    elif choice == "2":
        print(con)

    elif choice == "3":
        delete = input("Enter the contact name you want to delete: ")
        if delete in con:
            print(f"Found the contact {delete}}")
            del con[delete]
            print(f"Contact {delete} has been deleted")
        else:
            print(f"{delete} not found")

    elif choice == "4":
        search = input("Enter the contact name you want to search for: ")
        if search in con:
            print(f"Found the contact {search} : {con[search]}")
        else:
            print(f"{search} not found")

    elif choice == "5":
        print("Bye.....")
        break
    else:
        print("Invalid option! please select menu from 1 - 5")



'''





