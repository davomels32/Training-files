# === Student Registration Program ===

students = {}  # Store user accounts in a dictionary {username: {password, profile}}

# === Sign Up Function ===
def sign_up():
    username = input("Enter username: ")
    if username in students:
        print("Username already exists!")
        return
    
    password = input("Enter password: ")
    email = input("Enter email: ")

    # Create user entry
    students[username] = {'password': password, 'email': email, 'profile': {}}
    print(f"Account created for {username}!")

# === Login Function ===
def login():
    username = input("Username: ")
    password = input("Password: ")

    if username in students and students[username]['password'] == password:
        print(f"Welcome {username}!")
        return username
    else:
        print("Invalid credentials.")
        return None

# === Main Menu ===
def main_menu():
    while True:
        print("\n--- Student Registration System ---")
        print("1. Sign Up")
        print("2. Login")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            sign_up()
        elif choice == '2':
            user = login()
            if user:
                student_dashboard(user)
        elif choice == '3':
            break
        else:
            print("Invalid choice.")

# === Student Dashboard Placeholder ===
def student_dashboard(username):
    print(f"\nWelcome to your dashboard, {username}!")
    # Placeholder for profile and course registration features

main_menu()
