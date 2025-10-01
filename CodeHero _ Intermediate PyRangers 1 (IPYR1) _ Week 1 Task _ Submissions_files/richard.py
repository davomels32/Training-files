inventory = []
money = 1000  # Example money value for the user


def main():
    try:
        while True:
            print("\n1. Add inventory")
            print("2. Search inventory")
            print("3. View inventory")
            print("4. Place an order")
            print("5. Leave")
            choice = int(input("Pick a choice 1/2/3/4/5: "))
            print("")

            if choice == 1:
                add_inventory()
            elif choice == 2:
                search_inventory()
            elif choice == 3:
                print_inventory()
            elif choice == 4:
                ordering()
            elif choice == 5:
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please pick a valid option.")

    except ValueError:
        print("Please enter valid numbers.")


def add_inventory():
    try:
        name = input("What is the name of the product (q=quit): ").lower()
        if name == "q":
            return

        for product in inventory:
            if product["Name"] == name:
                print("The name of this product is already in use.")
                return

        price = float(input("What is the price of the product: "))
        stock = int(input("What is the stock of the product: "))

        if price < 1000 and stock > 0:
            product = {"Name": name, "Price": price, "Stock": stock}
            inventory.append(product)
            print("Product added successfully.")
            print_inventory()
        else:
            print("Invalid price or stock. Price must be less than 1000, and stock must be positive.")

    except ValueError:
        print("Invalid input! Please enter valid numbers for price and stock.")


def search_inventory():
    name = input("What is the name of the product to search for? ").lower()
    for product in inventory:
        if product["Name"] == name:
            print(f"Product found: {product}")
            return
    print("Product not found.")


def print_inventory():
    if not inventory:
        print("No products in inventory.")
    else:
        print("\nCurrent Inventory:")
        for product in inventory:
            print(f"Name: {product['Name']}, Price: {product['Price']}, Stock: {product['Stock']}")


def ordering():
    global money
    if not inventory:
        print("No products available for ordering.")
        return

    order_choice = input("What product would you like to buy? ").lower()
    for product in inventory:
        if product["Name"] == order_choice:
            if money < product["Price"]:
                print("Not enough money to buy this product.")
            elif product["Stock"] <= 0:
                print("Product is out of stock.")
            else:
                money -= product["Price"]
                product["Stock"] -= 1
                print(f"Successfully purchased {order_choice}. Remaining money: {money}")
                return
    print("Product not found in inventory.")


main()
