# Day 1–10: Build Your Own Shopping Cart 🛒

# --- Day 1: Introduction to Python ---
print(" Welcome to My Shop!")

# --- Day 2: Variables and Data Types ---
store_name = "Kiddy Mart"
print("Welcome to", store_name)

# --- Day 3: User Name Greeting ---
user_name = input("What's your name? ")
print("Hello,", user_name + "! Let's start shopping.")

# --- Day 4: Dictionary of Items for Sale (with prices) ---
items_for_sale = {
    "apple": 1.0,
    "banana": 0.5,
    "cookie": 1.5,
    "juice": 2.0,
    "toy": 3.0,
    "fufu": 25
}

# --- Day 5: Add to Cart ---
cart = []

# --- Day 6–7: Shopping with If/Else and Loop ---
print("\nItems available in store:")
print("apple - $1.0")
print("banana - $0.5")
print("cookie - $1.5")
print("juice - $2.0")
print("toy - $3.0")

print("\nType 'done' when finished.")
while True:
    item = input("Add to cart: ").lower()
    if item == "done":
        break
    elif item in items_for_sale:
        cart.append(item)
        print(item, "added to your cart!")
    else:
        print("Sorry, we don’t have that item.")

# --- Day 8: Removing Items ---
print("\nYour cart so far:", cart)
remove = input("Would you like to remove an item? Type the name or 'no': ").lower()
if remove != "no":
    if remove in cart:
        cart.remove(remove)
        print(remove, "removed from your cart.")
    else:
        print("That item is not in your cart.")

# --- Day 9–10: Final Cart + Total ---
total = 0
print("\n🛒 Final Cart:")
i = 0
while i < len(cart):
    item = cart[i]
    print(item + ": $" + str(items_for_sale[item]))
    total += items_for_sale[item]
    i += 1

# --- Apply Discount ---
discount = 0
if total > 100:
    discount = 0.10
elif total > 50:
    discount = 0.05

if discount > 0:
    discount_amount = total * discount
    total -= discount_amount
    print(f"Discount applied: {int(discount*100)}% off (-${round(discount_amount, 2)})")

print("Total price:", round(total, 2))
print("\nThank you for shopping at", store_name + "!")
