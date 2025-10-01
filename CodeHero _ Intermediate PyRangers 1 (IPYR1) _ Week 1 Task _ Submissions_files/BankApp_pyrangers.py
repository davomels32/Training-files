# Function to create a new bank account
def create_account():
    account_number = input("Enter account number: ")
    account_holder = input("Enter account holder's name: ")
    balance = float(input("Enter initial balance: "))
    transaction_history = []
    return {
        "account_number": account_number,
        "account_holder": account_holder,
        "balance": balance,
        "transaction_history": transaction_history
    }


# Function to deposit money into the account
def deposit(account, amount):
    account["balance"] += amount
    account["transaction_history"].append(f"Deposited ${amount}")


# Function to withdraw money from the account
def withdraw(account, amount):
    if account["balance"] >= amount:
        account["balance"] -= amount
        account["transaction_history"].append(f"Withdrew ${amount}")
    else:
        print("Insufficient funds.")


# Function to display account information
def display_account_info(account):
    print("Account details:")
    print(f"Account Number: {account['account_number']}")
    print(f"Account Holder: {account['account_holder']}")
    print(f"Balance: ${account['balance']}")


# Function to display transaction history
def display_transaction_history(account):
    print("\nTransaction History:")
    for transaction in account["transaction_history"]:
        print(transaction)


# Function to display user account balance
def display_balance(account):
    print(f"Current Balance: ${account['balance']}")


# Main program
if __name__ == "__main__":
    # Create a new account
    account = create_account()

    # Display account information
    display_account_info(account)

    while True:
        print("\n1. Deposit\n2. Withdraw\n3. Display Balance\n4. Transaction History\n5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            deposit(account, amount)
            print("Deposit successful.")
        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            withdraw(account, amount)
        elif choice == "3":
            display_balance(account)
        elif choice == "4":
            display_transaction_history(account)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


