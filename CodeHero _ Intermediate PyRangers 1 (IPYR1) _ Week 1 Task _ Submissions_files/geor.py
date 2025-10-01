import uuid
import datetime

# Mock database for users and loans
users = {}
loans = []

# Helper function to generate unique account numbers
def generate_account_number():
    return str(uuid.uuid4())[:8]

# User class
class User:
    def __init__(self, name, age, address, phone):
        self.name = name
        self.age = age
        self.address = address
        self.phone = phone
        self.account_number = generate_account_number()
        self.savings_balance = 0.0

    def deposit(self, amount):
        if amount > 0:
            self.savings_balance += amount
            print(f"Deposited ${amount} to {self.name}'s savings account. New balance: ${self.savings_balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.savings_balance:
            self.savings_balance -= amount
            print(f"Withdrew ${amount} from {self.name}'s savings account. New balance: ${self.savings_balance}")
        else:
            print("Invalid withdrawal amount.")

# Loan class
class Loan:
    def __init__(self, user, amount):
        self.user = user
        self.amount = amount
        self.interest_rate = 0.05  # 5% interest rate
        self.remaining_balance = amount
        self.date_approved = None

    def apply_interest(self):
        if self.date_approved:
            interest = self.remaining_balance * self.interest_rate
            self.remaining_balance += interest
            print(f"Interest of ${interest:.2f} applied. New loan balance: ${self.remaining_balance:.2f}")

    def make_repayment(self, amount):
        if amount > 0:
            self.remaining_balance -= amount
            print(f"Repayment of ${amount} made. Remaining loan balance: ${self.remaining_balance:.2f}")
            if self.remaining_balance <= 0:
                print(f"Loan fully repaid for {self.user.name}.")
        else:
            print("Repayment amount must be positive.")

# Admin class
class Admin:
    def review_loan(self, loan, approval):
        approval = approval.strip().lower()
        if approval == "yes":
            loan.date_approved = datetime.date.today()
            loans.append(loan)
            print(f"Loan of ${loan.amount} approved for {loan.user.name}.")
        else:
            print(f"Loan of ${loan.amount} rejected for {loan.user.name}.")

# System setup with fake users
fake_users = [
    {"name": "Alice Johnson", "age": 30, "address": "123 Maple St", "phone": "555-1234"},
    {"name": "Bob Smith", "age": 40, "address": "456 Oak St", "phone": "555-5678"},
]

# Register fake users
for user_data in fake_users:
    user = User(**user_data)
    users[user.account_number] = user
    print(f"Registered user {user.name} with account number {user.account_number}.")

# Example usage
admin = Admin()
user1 = list(users.values())[0]

# Deposits and withdrawals
user1.deposit(500)
user1.withdraw(200)

# Loan application
loan1 = Loan(user1, 1000)
admin.review_loan(loan1, approval="yes")

# Loan repayment and interest
if loan1.date_approved:
    loan1.apply_interest()
    loan1.make_repayment(500)
    loan1.apply_interest()
    loan1.make_repayment(600)
