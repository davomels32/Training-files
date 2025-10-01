# Product list (available products and their prices)
products = {
    "apple": 0.50,
    "banana": 0.30,
    "orange": 0.40,
    "milk": 1.50,
    "bread": 2.00
}

# Initialize an empty shopping cart
cart = {}
while True:
    # Display the menu
    print("Shopping Cart Program")
    print("Options:")
    print("1. View Products")
    print("2. Add Product to Cart")
    print("3. Remove Product from Cart")
    print("4. View Cart")
    print("5. View Total Spent")
    print("6. Exit")

    # Prompt user for an action
    choice = input("Enter your choice (1-6): ")

    if choice == "1":  # View Products
        print("\nAvailable Products:")
        for product, price in products.items():
            print(f"{product.title()}: ${price:.2f}")
    elif choice == "2":  # Add Product to Cart
        product = input("Enter the product name to add: ").lower()
        if product in products:
            quantity = int(input(f"Enter the quantity of {product}: "))
            if product in cart:
                cart[product] += quantity
            else:
                cart[product] = quantity
            print(f"{quantity} x {product.title()} added to cart.")
        else:
            print("Product not found.")
    elif choice == "3":  # Remove Product from Cart
        product = input("Enter the product name to remove: ").lower()
        if product in cart:
            quantity = int(input(f"Enter the quantity of {product} to remove: "))
            if quantity >= cart[product]:
                del cart[product]
                print(f"All {product.title()} removed from the cart.")
            else:
                cart[product] -= quantity
                print(f"{quantity} x {product.title()} removed from the cart.")
        else:
            print("Product not in cart.")
    elif choice == "4":  # View Cart
        if not cart:
            print("Your cart is empty.")
        else:
            print("\nYour Shopping Cart:")
            for product, quantity in cart.items():
                print(f"{product.title()} - Quantity: {quantity}, Total: ${products[product] * quantity:.2f}")
    elif choice == "5":  # View Total Spent
        total_spent = sum(products[product] * quantity for product, quantity in cart.items())
        print(f"Total amount spent: ${total_spent:.2f}")
    elif choice == "6":  # Exit
        print("Exiting program. Thank you for shopping!")
    else:
        print("Invalid choice. Please select a valid option.")
