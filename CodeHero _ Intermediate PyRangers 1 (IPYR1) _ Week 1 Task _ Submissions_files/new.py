# Define a dictionary to store item details
items = {
    "apple": 0.75,
    "banana": 0.50,
    "orange": 0.80,
    "grape": 1.00
}

# Define an empty shopping cart list to store selected items
shopping_cart = []


# Function to display available items
def display_items():
    print("Available items:")
    for item, price in items.items():
        print(f"{item}: ${price}")


# Function to add items to the shopping cart
def add_to_cart(item, quantity):
    if item in items:
        shopping_cart.append({"item": item, "quantity": quantity})
        print(f"{quantity} {item}(s) added to the cart.")
    else:
        print("Item not available.")
add_to_cart(12,13)

# Function to calculate the total cost of items in the shopping cart
def calculate_total():
    total = 0
    for item in shopping_cart:
        total += items[item["item"]] * item["quantity"]
    return total


# Function to display the shopping cart
def display_cart():
    print("\nShopping Cart:")
    for item in shopping_cart:
        print(f"{item['quantity']} {item['item']} - ${items[item['item']] * item['quantity']:.2f}")


# Main program loop
while True:
    print("\n1. Display Available Items")
    print("2. Add Item to Cart")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_items()
    elif choice == "2":
        item = input("Enter item name: ").lower()
        if item in items:
            quantity = int(input("Enter quantity: "))
            add_to_cart(item, quantity)
        else:
            print("Item not available.")
    elif choice == "3":
        if shopping_cart:
            display_cart()
            print(f"\nTotal: ${calculate_total():.2f}")
        else:
            print("Your shopping cart is empty.")
    elif choice == "4":
        if shopping_cart:
            total = calculate_total()
            print(f"Thank you for shopping! Your total is ${total:.2f}")
            shopping_cart = []  # Empty the cart after checkout
        else:
            print("Your shopping cart is empty.")
    elif choice == "5":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")
