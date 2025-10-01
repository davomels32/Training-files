from tkinter import *

import getpass

# === Data Storage ===
students = {}  # Store data as {username: {'password': str, 'profile': dict}}

# === Sign Up ===
def sign_up():
    print("\n=== Student Sign Up ===")
    username = input("Enter a username: ").strip()

    if username in students:
        print("Username already exists. Try again.")
        return

    password = getpass.getpass("Enter a password: ")
    confirm_password = getpass.getpass("Confirm password: ")

    if password != confirm_password:
        print("Passwords do not match!")
        return

    # Collect profile information
    print("\n--- Profile Information ---")
    full_name = input("Full Name: ").strip()
    gender = input("Gender (M/F): ").strip()
    dob = input("Date of Birth (YYYY-MM-DD): ").strip()
    email = input("Email: ").strip()
    phone = input("Phone Number: ").strip()
    program = input("Program of Study: ").strip()
    level = input("Academic Level (Year): ").strip()

    # Save data
    students[username] = {
        'password': password,
        'profile': {
            'Full Name': full_name,
            'Gender': gender,
            'Date of Birth': dob,
            'Email': email,
            'Phone': phone,
            'Program': program,
            'Level': level
        }
    }
    print(f"\nAccount created successfully for {username}!")

# === Login ===
def login():
    print("\n=== Student Login ===")
    username = input("Enter your username: ").strip()
    password = getpass.getpass("Enter your password: ")

    if username in students and students[username]['password'] == password:
        print(f"\nWelcome back, {username}!")
        view_profile(username)
    else:
        print("Invalid username or password.")

# === View Profile ===
def view_profile(username):
    profile = students[username]['profile']
    print("\n=== Student Profile ===")
    for key, value in profile.items():
        print(f"{key}: {value}")

# === Main Menu ===
def main_menu():
    while True:
        print("\n=== Student Registration System ===")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == '1':
            sign_up()
        elif choice == '2':
            login()
        elif choice == '3':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")



#creating the base Tkinter window to hold the tkinter widget. (Everything is a widget on tkinter)
window = Tk()
label1 =Label(window, text= "David window")
label2 =Label(window, text= "Registration")
label1.grid(row=0, column=0)
label2.grid(row= 1, column=0)


entry = Entry(window)
entry.grid(row=3, column=0, )
button = Button(window, text= "Register",padx= "50", pady="20", command= sign_up, fg="blue", bg= "#7c6a6a") #To disable a button state="disabled" to create a button to do somethin you use command=
button.grid(row=2, column=0)







window.mainloop()