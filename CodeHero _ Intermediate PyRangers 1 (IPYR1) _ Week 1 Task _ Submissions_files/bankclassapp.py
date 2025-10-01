class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self._balance = 0

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            print(f"Deposited ₦{amount}. New balance: ₦{self._balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > 0:
            if self._balance >= amount:
                self._balance -= amount
                print(f"Withdrew ₦{amount}. New balance: ₦{self._balance}")
            else:
                print("Insufficient funds!")
        else:
            print("Withdrawal amount must be positive.")

    def check_balance(self):
        print(f"Balance for {self.owner}: ₦{self._balance}")


class BankApp:
    def __init__(self):
        self.accounts = {}  # {username: BankAccount}

    def register(self):
        name = input("Enter your name to register: ").strip()
        if name in self.accounts:
            print("This name is already registered.")
        else:
            self.accounts[name] = BankAccount(name)
            print(f"Account created successfully for {name}!")

    def login(self):
        name = input("Enter your name to login: ").strip()
        if name in self.accounts:
            print(f"Welcome back, {name}!")
            self.account_menu(self.accounts[name])
        else:
            print("Account not found. Please register first.")

    def account_menu(self, account):
        while True:
            print(f"\n--- {account.owner}'s Account Menu ---")
            print("1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Logout")

            choice = input("Choose an option (1-4): ").strip()

            if choice == '1':
                try:
                    amount = float(input("Enter amount to deposit: "))
                    account.deposit(amount)
                except ValueError:
                    print("Invalid input. Please enter a number.")
            elif choice == '2':
                try:
                    amount = float(input("Enter amount to withdraw: "))
                    account.withdraw(amount)
                except ValueError:
                    print("Invalid input. Please enter a number.")
            elif choice == '3':
                account.check_balance()
            elif choice == '4':
                print("Logging out...")
                break
            else:
                print("Invalid choice. Please try again.")

    def run(self):
        while True:
            print("\n=== Welcome to the Banking App ===")
            print("1. Register")
            print("2. Login")
            print("3. Exit")

            choice = input("Choose an option (1-3): ").strip()

            if choice == '1':
                self.register()
            elif choice == '2':
                self.login()
            elif choice == '3':
                print("Thank you for using the Banking App. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = BankApp()
    app.run()
