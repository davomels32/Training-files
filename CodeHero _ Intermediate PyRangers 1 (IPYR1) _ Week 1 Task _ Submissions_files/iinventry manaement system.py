# Inventory Manager Program

# Sample data structure for products
inventory = [
    {"name": "Laptop", "price": 1200.00, "quantity": 5},
    {"name": "Phone", "price": 800.00, "quantity": 10},
    {"name": "Headphones", "price": 150.00, "quantity": 20},
]

def display_inventory():
    """Display the inventory."""
    print("\nCurrent Inventory:")
    print(f"{'Name':<15}{'Price':<10}{'Quantity':<10}")
    print("-" * 35)
    for product in inventory:
        print(f"{product['name']:<15}{product['price']:<10.2f}{product['quantity']:<10}")
    print("-" * 35)

def add_product():
    """Add a new product to the inventory."""
    try:
        name = input("Enter product name: ")
        price = float(input("Enter product price: "))
        quantity = int(input("Enter product quantity: "))
        inventory.append({"name": name, "price": price, "quantity": quantity})
        print(f"Product '{name}' added successfully.")
    except ValueError:
        print("Invalid data! Price must be a number and not words/ letters")

    except Exception as e:
        print(f"An error occurred while add product {e}")

def search_product():
    """Search for products by name."""
    search_name = input("Enter product name to search: ").lower()
    found_products = [p for p in inventory if search_name in p['name'].lower()]
    if found_products:
        print("\nSearch Results:")
        print(f"{'Name':<15}{'Price':<10}{'Quantity':<10}")
        print("-" * 35)
        for product in found_products:
            print(f"{product['name']:<15}{product['price']:<10.2f}{product['quantity']:<10}")
    else:
        print("No products found with that name.")

def sort_products():
    """Sort products by name or price."""
    criteria = input("Sort by 'name' or 'price': ").lower()
    if criteria not in {"name", "price"}:
        print("Invalid sort criteria. Please choose 'name' or 'price'.")
        return
    inventory.sort(key=lambda x: x[criteria])
    print(f"Products sorted by {criteria}.")

def update_product():
    """Update details of an existing product."""
    name = input("Enter the product name to update: ").lower()
    for product in inventory:
        if product['name'].lower() == name:
            print(f"Current details: {product}")
            product['price'] = float(input("Enter new price: "))
            product['quantity'] = int(input("Enter new quantity: "))
            print(f"Product '{product['name']}' updated successfully.")
            return
    print("Product not found.")

def remove_product():
    """Remove a product from the inventory."""
    name = input("Enter the product name to remove: ").lower()
    for product in inventory:
        if product['name'].lower() == name:
            inventory.remove(product)
            print(f"Product '{product['name']}' removed successfully.")
            return
    print("Product not found.")

# Main menu
def main():
    while True:
        print("\nInventory Manager")
        print("1. Display Inventory")
        print("2. Add Product")
        print("3. Search Product")
        print("4. Sort Products")
        print("5. Update Product")
        print("6. Remove Product")
        print("7. Exit")

        choice = input("Enter your choice: ")
        if choice == "1":
            display_inventory()
        elif choice == "2":
            add_product()
        elif choice == "3":
            search_product()
        elif choice == "4":
            sort_products()
        elif choice == "5":
            update_product()
        elif choice == "6":
            remove_product()
        elif choice == "7":
            print("Exiting Inventory Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

# Run the program
if __name__ == "__main__":
    main()
