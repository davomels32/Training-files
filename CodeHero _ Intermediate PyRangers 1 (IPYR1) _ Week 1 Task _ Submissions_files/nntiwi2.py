import matplotlib.pyplot as plt
import numpy as np

# Step 1: Collect user inputs
names = []
amounts = []

print("Enter your daily spending. Type 'done' when finished.")

while True:
    category = input("Enter category (Food, Transport, Entertainment, etc.): ")

    if category.lower() == 'done':
        break

    # Error handling for empty category input
    if category.strip() == "":
        print("Error: Category cannot be empty. Please enter a valid category.")
        continue

    # Error handling for non-numeric or negative amount
    amount = input(f"Enter amount spent on {category}: ")

    try:
        amount = float(amount)

        # Error handling for negative amounts
        if amount < 0:
            print("Error: Amount cannot be negative. Please enter a valid positive amount.")
            continue

        # Check if the category already exists, and add the amount together if it does
        if category in names:
            idx = names.index(category)
            amounts[idx] += amount  # Add to the existing amount
        else:
            names.append(category)
            amounts.append(amount)  # Add a new category

    except ValueError:
        # Error handling for non-numeric input
        print("Error: Please enter a valid number for the amount.")

# Step 2: Prepare numpy array
amounts_np = np.array(amounts)

# Step 3: Plot the Pie Chart
plt.figure(figsize=(8, 8))
plt.pie(amounts_np, labels=names, autopct='%1.0f%%', startangle=140, shadow = True)
plt.title('Monthly Expense Distribution')
plt.show()
