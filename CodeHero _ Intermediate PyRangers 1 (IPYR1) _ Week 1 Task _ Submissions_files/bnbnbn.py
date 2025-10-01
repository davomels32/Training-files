# 🛒 Shopping Cart Program

cart = []  # empty list to hold items
prices = {  # dictionary of available items with prices
    "apple": 100,
    "banana": 50,
    "bread": 200,
    "milk": 150,
    "eggs": 250
}

def show_menu():
    print("\n===== SHOPPING CART MENU =====")
    print("1. Add item to cart")
    print("2. View cart")
    print("3. Remove item from cart")
    print("4. Checkout")
    print("5. Exit")

while True:
    show_menu()
    choice = input("Choose an option (1-5): ")

    if choice == "1":
        print("\nAvailable items:")
        for item, price in prices.items():
            print(f"- {item} : {price} Naira")

        item = input("Enter item name to add: ").lower()
        if item in prices:
            cart.append(item)
            print(f"✅ {item} added to cart.")
        else:
            print("❌ Item not available.")

    elif choice == "2":
        if not cart:
            print("\n🛒 Your cart is empty.")
        else:
            print("\nYour cart contains:")
            for i, item in enumerate(cart, 1):
                print(f"{i}. {item} - {prices[item]} Naira")

    elif choice == "3":
        if not cart:
            print("\n🛒 Your cart is empty.")
        else:
            print("\nSelect item number to remove:")
            for i, item in enumerate(cart, 1):
                print(f"{i}. {item}")
            try:
                remove_index = int(input("Enter number: ")) - 1
                removed_item = cart.pop(remove_index)
                print(f"🗑 {removed_item} removed from cart.")
            except (ValueError, IndexError):
                print("❌ Invalid choice.")

    elif choice == "4":
        if not cart:
            print("\n🛒 Your cart is empty. Nothing to checkout.")
        else:
            total = sum(prices[item] for item in cart)
            print("\n🧾 Checkout Receipt")
            for item in cart:
                print(f"- {item} : {prices[item]} Naira")
            print(f"Total = {total} Naira")
            cart.clear()
            print("✅ Checkout complete. Cart is now empty.")

    elif choice == "5":
        print("👋 Thank you for shopping. Goodbye!")
        break

    else:
        print("❌ Invalid option. Please choose 1-5.")
