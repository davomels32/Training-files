# Store users and their loan histories in memory
users = {"david": "ileri"}  # Format: {username: password}
loan_histories = {}  # Format: {username: [loan1, loan2, ...]}
current_user = None

# ---------------------------
# AUTHENTICATION
# ---------------------------

def register_user():
    print("\n=== Register ===")
    username = input("Choose a username: ")
    if username in users:
        print("Username already exists.")
        return
    password = input("Choose a password: ")
    users[username] = password
    print("Registration successful!")

def login_user():
    global current_user
    print("\n=== Login ===")
    username = input("Username: ")
    password = input("Password: ")

    if users.get(username) == password:
        current_user = username
        print(f"Login successful! Welcome, {username}.")
        return True
    else:
        print("Invalid username or password.")
        return False

# ---------------------------
# LOAN FUNCTIONS
# ---------------------------

def calculate_emi(principal, annual_rate, months):
    monthly_rate = annual_rate / (12 * 100)
    if monthly_rate == 0:
        return round(principal / months, 2)
    power = (1 + monthly_rate) ** months
    emi = (principal * monthly_rate * power) / (power - 1)
    return round(emi, 2)

def apply_for_loan():
    try:
        amount = float(input("Enter loan amount (₦): "))
        rate = 0.1
        duration = int(input("Enter loan duration (months): "))
        print("The interest rate is;",rate,"%")
        emi = calculate_emi(amount, rate, duration)

        loan = {
            "amount": amount,
            "rate": rate,
            "duration": duration,
            "emi": emi
        }

        # Save loan to user's history
        if current_user not in loan_histories:
            loan_histories[current_user] = []
        loan_histories[current_user].append(loan)

        print(f"\nLoan Approved! Monthly EMI: ₦{emi}\n")
    except ValueError:
        print("Invalid input. Please enter numeric values.")

def view_loan_history():
    history = loan_histories.get(current_user, [])
    if not history:
        print("No loan history found.")
    else:
        print("\n--- Loan History ---")
        for idx, loan in enumerate(history, start=1):
            print(f"{idx}. ₦{loan['amount']} at {loan['rate']}% for {loan['duration']} months | EMI: ₦{loan['emi']}")
        print()

# ---------------------------
# MENUS
# ---------------------------

def main_menu():
    while True:
        print("\n=== Welcome to the Loan App ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            register_user()
        elif choice == '2':
            if login_user():
                loan_menu()
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

def loan_menu():
    while True:
        print("\n=== Loan Menu ===")
        print("1. Apply for Loan")
        print("2. View Loan History")
        print("3. Logout")
        choice = input("Choose an option (1-3): ")

        if choice == '1':
            apply_for_loan()
        elif choice == '2':
            view_loan_history()
        elif choice == '3':
            print("Logged out.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main_menu()
