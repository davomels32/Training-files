# Product Inventory Manager Program

# Step 1: Inventory list (list of dictionaries)
inventory = []

# Step 2: Function to add a product
def add_product(name, price, stock):
    product = {'name': name, 'price': price, 'stock': stock}
    inventory.append(product)
    print(f"Added {name} to inventory.")

# Step 3: Function to capture user input and add a product
def add_product_input():
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    stock = int(input("Enter product stock: "))
    add_product(name, price, stock)

# Step 4: Function to search for a product by name
def search_product(name):
    for product in inventory:
        if product['name'].lower() == name.lower():
            return product
    return None

# Step 5: Function to sort inventory by name or price
def sort_inventory(by='name'):
    if by == 'name':
        return sorted(inventory, key=lambda x: x['name'].lower())
    elif by == 'price':
        return sorted(inventory, key=lambda x: x['price'])

# Step 6: Allow users to update products
def update_product(name, new_price=None, new_stock=None):
    product = search_product(name)
    if product:
        if new_price:
            product['price'] = new_price
        if new_stock:
            product['stock'] = new_stock
        print(f"{name} updated.")
    else:
        print(f"{name} not found.")

# Step 7: Allow users to remove products
def remove_product(name):
    global inventory
    inventory = [product for product in inventory if product['name'].lower() != name.lower()]
    print(f"{name} removed from inventory.")

# Main program loop to interact with the user
while True:
    print("\nInventory Manager")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Sort Inventory")
    print("4. Update Product")
    print("5. Remove Product")
    print("6. Exit")

    choice = input("Choose an option: ")

    if choice == '1':
        add_product_input()
    elif choice == '2':
        name = input("Enter product name to search: ")
        result = search_product(name)
        if result:
            print(result)
        else:
            print("Product not found.")
    elif choice == '3':
        by = input("Sort by 'name' or 'price': ").lower()
        sorted_inventory = sort_inventory(by=by)
        print(f"Sorted by {by.capitalize()}: {sorted_inventory}")
    elif choice == '4':
        name = input("Enter product name to update: ")
        new_price = float(input("Enter new price (or press enter to skip): ") or 0)
        new_stock = int(input("Enter new stock (or press enter to skip): ") or 0)
        update_product(name, new_price if new_price else None, new_stock if new_stock else None)
    elif choice == '5':
        name = input("Enter product name to remove: ")
        remove_product(name)
    elif choice == '6':
        break
    else:
        print("Invalid choice, please try again.")
