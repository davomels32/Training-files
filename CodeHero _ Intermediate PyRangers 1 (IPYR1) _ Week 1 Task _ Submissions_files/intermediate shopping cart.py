# Shopping Cart Program

# List of products
products = [
    {"id": 1, "name": "Laptop", "price": 1200},
    {"id": 2, "name": "Smartphone", "price": 800},
    {"id": 3, "name": "Headphones", "price": 150},
    {"id": 4, "name": "Keyboard", "price": 70},
    {"id": 5, "name": "Mouse", "price": 40},
    {"id": 6, "name": "Monitor", "price": 300},
    {"id": 7, "name": "Printer", "price": 250},
    {"id": 8, "name": "Webcam", "price": 90},
    {"id": 9, "name": "External Hard Drive", "price": 200},
    {"id": 10, "name": "Speaker", "price": 180},
    {"id": 11, "name": "Tablet", "price": 500},
    {"id": 12, "name": "Smartwatch", "price": 220},
    {"id": 13, "name": "Router", "price": 130},
    {"id": 14, "name": "Projector", "price": 600},
    {"id": 15, "name": "Graphics Card", "price": 900},
]

cart = {}

promo_codes = {
    "SAVE10": 0.10,
    "SAVE20": 0.20,
}

applied_promo_discount = 0.0

def show_products():
    print("\nAvailable Products:")
    for product in products:
        print(f"{product['id']}. {product['name']} - ${product['price']}")

def search_products(query):
    print("\nSearch Results:")
    found = False
    for product in products:
        if query.lower() in product['name'].lower():
            print(f"{product['id']}. {product['name']} - ${product['price']}")
            found = True
    if not found:
        print("No products found.")

def add_item():
    show_products()
    product_id = int(input("\nEnter the product ID to add: "))
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        print("Quantity must be positive.")
        return
    if any(p["id"] == product_id for p in products):
        if product_id in cart:
            cart[product_id] += quantity
        else:
            cart[product_id] = quantity
        print("Item added to cart.")
    else:
        print("Invalid product ID.")

def remove_item():
    view_cart()
    product_id = int(input("\nEnter the product ID to remove: "))
    if product_id in cart:
        del cart[product_id]
        print("Item removed from cart.")
    else:
        print("Item not in cart.")

def update_quantity():
    view_cart()
    product_id = int(input("\nEnter the product ID to update quantity: "))
    if product_id in cart:
        quantity = int(input("Enter new quantity: "))
        if quantity <= 0:
            del cart[product_id]
            print("Quantity set to 0, item removed.")
        else:
            cart[product_id] = quantity
            print("Quantity updated.")
    else:
        print("Item not in cart.")

def clear_cart():
    global cart
    cart = {}
    print("Cart cleared.")

def apply_promo():
    global applied_promo_discount
    code = input("Enter promo code: ").strip().upper()
    if code in promo_codes:
        applied_promo_discount = promo_codes[code]
        print(f"Promo code applied: {int(applied_promo_discount*100)}% off.")
    else:
        print("Invalid promo code.")

def view_cart():
    if not cart:
        print("\nYour cart is empty.")
        return
    print("\nYour Cart:")
    for pid, qty in cart.items():
        product = next((p for p in products if p["id"] == pid), None)
        if product:
            print(f"{product['name']} - ${product['price']} x {qty} = ${product['price'] * qty}")

def calculate_total():
    subtotal = sum(
        next(p for p in products if p["id"] == pid)["price"] * qty
        for pid, qty in cart.items()
    )
    discount = 0
    if subtotal > 2000:
        discount += 0.10
    discount += applied_promo_discount
    total_discount = subtotal * discount
    total = subtotal - total_discount
    print(f"\nSubtotal: ${subtotal:.2f}")
    print(f"Discount: -${total_discount:.2f}")
    print(f"Total: ${total:.2f}")

def main():
    while True:
        print("\n==== Shopping Cart Menu ====")
        print("1. View Products")
        print("2. Search Products")
        print("3. Add Item to Cart")
        print("4. Remove Item from Cart")
        print("5. Update Item Quantity")
        print("6. View Cart")
        print("7. Clear Cart")
        print("8. Apply Promo Code")
        print("9. Calculate Total")
        print("0. Exit")

        choice = input("Enter your choice: ").strip()
        if choice == "1":
            show_products()
        elif choice == "2":
            query = input("Enter search term: ")
            search_products(query)
        elif choice == "3":
            add_item()
        elif choice == "4":
            remove_item()
        elif choice == "5":
            update_quantity()
        elif choice == "6":
            view_cart()
        elif choice == "7":
            clear_cart()
        elif choice == "8":
            apply_promo()
        elif choice == "9":
            calculate_total()
        elif choice == "0":
            print("Thank you for shopping!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
