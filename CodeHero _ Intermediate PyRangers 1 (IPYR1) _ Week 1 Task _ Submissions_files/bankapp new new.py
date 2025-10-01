# Initialize an empty dictionary to store account data
accounts = {}


# Function to create an account
def create_account(name, initial_balance=0.0):
    if name in accounts:
        return f"Account for {name} already exists."
    accounts[name] = initial_balance
    return f"Account created for {name} with balance {initial_balance}"


# Function to deposit money into an account
def deposit(name, amount):
    if name in accounts:
        accounts[name] += amount
        return f"{amount} deposited. New balance: {accounts[name]}"
    return "Account not found."


# Function to withdraw money from an account
def withdraw(name, amount):
    if name in accounts:
        if accounts[name] >= amount:
            accounts[name] -= amount
            return f"{amount} withdrawn. New balance: {accounts[name]}"
        return "Insufficient balance."
    return "Account not found."


# Function to check account balance
def check_balance(name):
    if name in accounts:
        return f"Balance for {name}: {accounts[name]}"
    return "Account not found."


# Main function to display the menu and handle user input
def main():
    while True:
        print("\n--- Banking System Menu ---")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Check Balance")
        print("5. Exit")

        # Get user choice
        choice = input("Select an option (1-5): ")

        if choice == '1':
            name = input("Enter your name: ")
            initial_balance = 0.0
            print(create_account(name, initial_balance))

        elif choice == '2':
            name = input("Enter your name: ")
            amount = float(input("Enter deposit amount: "))
            print(deposit(name, amount))

        elif choice == '3':
            name = input("Enter your name: ")
            amount = float(input("Enter withdrawal amount: "))
            print(withdraw(name, amount))

        elif choice == '4':
            name = input("Enter your name: ")
            print(check_balance(name))

        elif choice == '5':
            print("Exiting the Banking System. Goodbye!")
            break

        else:
            print("Invalid option. Please select a valid option.")


# Run the main function to start the banking system
main()
