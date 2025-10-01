import matplotlib.pyplot as plt

class ExpenseTracker:
    def __init__(self):
        self.expenses = {}

    def add_expense(self, category, amount):
        if category in self.expenses:
            self.expenses[category] += amount
        else:
            self.expenses[category] = amount

    def total_expenses(self):
        return sum(self.expenses.values())

    def visualize_expenses(self):
        categories = list(self.expenses.keys())
        amounts = list(self.expenses.values())

        plt.figure(figsize=(8, 6))
        plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
        plt.title('Monthly Expenses')
        plt.axis('equal')
        plt.show()

def read_expenses_from_file(filename):
    expenses = {}
    with open(filename, 'r') as file:
        for line in file:
            category, amount = line.strip().split(',')
            expenses[category] = float(amount)
    return expenses

def save_expenses_to_file(expenses, filename):
    with open(filename, 'w') as file:
        for category, amount in expenses.items():
            file.write(f"{category},{amount}\n")

def main():
    expense_tracker = ExpenseTracker()

    # Load expenses from file
    filename = 'expenses.txt'
    try:
        expense_tracker.expenses = read_expenses_from_file(filename)
    except FileNotFoundError:
        print("No expense data found.")

    while True:
        print("\nExpense Tracker Menu:")
        print("1. Add Expense")
        print("2. View Total Expenses")
        print("3. Visualize Expenses")
        print("4. Save Expenses to File")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            category = input("Enter expense category: ")
            amount = float(input("Enter expense amount: "))
            expense_tracker.add_expense(category, amount)
        elif choice == "2":
            print(f"Total expenses: ${expense_tracker.total_expenses():.2f}")
        elif choice == "3":
            expense_tracker.visualize_expenses()
        elif choice == "4":
            save_expenses_to_file(expense_tracker.expenses, filename)
            print("Expenses saved to file.")
        elif choice == "5":
            save_expenses_to_file(expense_tracker.expenses, filename)
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
