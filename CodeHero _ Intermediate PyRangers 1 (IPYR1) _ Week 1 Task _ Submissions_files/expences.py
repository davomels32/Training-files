import csv
import os
import matplotlib.pyplot as plt

# Expense class for storing expense data
class Expense:
    def __init__(self, category, amount):
        self.category = category
        self.amount = amount

# Function to add a new expense
def add_expense(expenses):
    try:
        category = input("Enter expense category (e.g., Food, Transport, etc.): ").capitalize()
        amount = float(input("Enter the expense amount: "))
        expense = Expense(category, amount)
        expenses.append(expense)
        print(f"Added expense: {category} - ${amount:.2f}")
    except ValueError as e:
        print(f"Error: Invalid amount entered. {e}")

# Function to view total expenses by category
def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    total_by_category = {}
    for expense in expenses:
        if expense.category in total_by_category:
            total_by_category[expense.category] += expense.amount
        else:
            total_by_category[expense.category] = expense.amount
    
    print("\n--- Expense Summary ---")
    for category, total in total_by_category.items():
        print(f"{category}: ${total:.2f}")
    print("-----------------------")

# Function to export expenses to a CSV file
def export_expenses_to_csv(expenses, filename="expenses.csv"):
    try:
        with open(filename, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Category", "Amount"])
            for expense in expenses:
                writer.writerow([expense.category, expense.amount])
        print(f"Expenses exported successfully to {filename}")
    except Exception as e:
        print(f"Error: Unable to write to file. {e}")

# Function to load expenses from a CSV file
def load_expenses_from_csv(filename="expenses.csv"):
    expenses = []
    if not os.path.exists(filename):
        print(f"No file found: {filename}")
        return expenses
    
    try:
        with open(filename, mode='r') as file:
            reader = csv.reader(file)
            next(reader)  # Skip the header row
            for row in reader:
                category, amount = row
                expenses.append(Expense(category, float(amount)))
        print(f"Loaded expenses from {filename}")
    except Exception as e:
        print(f"Error: Unable to read from file. {e}")
    
    return expenses

# Function to generate and display a pie chart of expenses by category
def visualize_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    
    total_by_category = {}
    for expense in expenses:
        if expense.category in total_by_category:
            total_by_category[expense.category] += expense.amount
        else:
            total_by_category[expense.category] = expense.amount

    # Data for the pie chart
    categories = list(total_by_category.keys())
    amounts = list(total_by_category.values())

    # Plotting the pie chart
    plt.figure(figsize=(7, 7))
    plt.pie(amounts, labels=categories, autopct='%1.1f%%', startangle=140)
    plt.title('Expense Distribution by Category')
    plt.axis('equal')  # Equal aspect ratio ensures that pie is drawn as a circle.
    plt.show()

# Main program loop
def main():
    expenses = load_expenses_from_csv()

    while True:
        print("\n1. Add Expense")
        print("2. View Total Expenses")
        print("3. Export Expenses to CSV")
        print("4. Visualize Expenses")
        print("5. Exit")
        
        choice = input("Choose an option: ")
        
        if choice == '1':
            add_expense(expenses)
        elif choice == '2':
            view_expenses(expenses)
        elif choice == '3':
            export_expenses_to_csv(expenses)
        elif choice == '4':
            visualize_expenses(expenses)
        elif choice == '5':
            export_expenses_to_csv(expenses)  # Auto-save before exit
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, 3, 4, or 5.")

if __name__ == "__main__":
    main()
