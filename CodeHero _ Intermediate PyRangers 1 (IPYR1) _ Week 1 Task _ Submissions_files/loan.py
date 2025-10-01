import getpass

# In-memory storage for users and loan applications
users = {}
loan_applications = []


# User Registration and Authentication
def register_user():
    print("Register a new account")
    username = input("Enter a username: ")
    if username in users:
        print("Username already exists. Please choose a different username.")
        return
    password = getpass.getpass("Enter a password: ")
    users[username] = password
    print("Registration successful!")


def authenticate_user():
    print("User login")
    username = input("Enter your username: ")
    if username not in users:
        print("Username not found. Please register first.")
        return None
    password = getpass.getpass("Enter your password: ")
    if users[username] == password:
        print("Login successful!")
        return username
    else:
        print("Incorrect password. Please try again.")
        return None


# Loan Application Process
def apply_for_loan(username):
    print(f"Loan Application for {username}")
    try:
        loan_amount = float(input("Enter loan amount: "))
        duration = int(input("Enter loan duration (in months): "))
        interest_rate = float(input("Enter interest rate (in percentage): "))
    except ValueError:
        print("Invalid input. Please enter numerical values for amount, duration, and interest rate.")
        return

    loan_application = {
        "username": username,
        "loan_amount": loan_amount,
        "duration": duration,
        "interest_rate": interest_rate,
        "status": "Pending"
    }
    loan_applications.append(loan_application)
    print("Loan application submitted successfully!")


def main():
    while True:
        print("\nLoan Application System")
        print("1. Register")
        print("2. Login")
        print("3. Apply for Loan")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == '1':
            register_user()
        elif choice == '2':
            current_user = authenticate_user()
        elif choice == '3':
            if 'current_user' in locals() and current_user:
                apply_for_loan(current_user)
            else:
                print("You need to login first.")
        elif choice == '4':
            print("Exiting the application.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
