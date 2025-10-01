# 🛍️ Shopping Cart Program – Days 1–5 with while loop only
'''
# Day 1: Welcome Message with Emoji
print("🛍️ Welcome to My Shop!")
print("Let's go shopping! 🛒")

# Day 2: Store Name Variable
store_name = "Kiddy Mart"
print("You are shopping at:", store_name)

# Day 3: User Name Input and Greeting
user_name = input("What's your name? ")
print("Hello", user_name + "! Let's begin your shopping adventure.")

# Day 4: Dictionary of Items for Sale (with prices)
items_for_sale = {
    "apple": 1.0,
    "banana": 0.5,
    "cookie": 1.5,
    "juice": 2.0,
    "toy": 3.0
}

# Manually display the items (no for loop)
print("\n🛒 Items available in", store_name + ":")
print("apple - $", items_for_sale["apple"])
print("banana - $", items_for_sale["banana"])
print("cookie - $", items_for_sale["cookie"])
print("juice - $", items_for_sale["juice"])
print("toy - $", items_for_sale["toy"])

# Day 5: Add Items with while loop
cart = []

print("\nType the name of the item to add to your cart.")
print("Type 'done' when you are finished shopping.\n")

item = ""
while item != "done":
    item = input("Add to cart: ").lower()
    if item == "done":
        break
    elif item in items_for_sale:
        cart.append(item)
        print(item.capitalize(), "added to your cart.")
    else:
        print("Sorry, that item is not available.")

print("\n🧺 Your final cart:", cart)
'''



# 🛍️ Shopping Cart Program – Add Items and Show Total (No for loop)

# Welcome Message
print("🛍️ Welcome to My Shop!")
print("Let's go shopping! 🛒")

# Store Name
store_name = "Kiddy Mart"
print("You are shopping at:", store_name)

# User Greeting
user_name = input("What's your name? ")
print("Hello", user_name + "! Let's begin your shopping adventure.")

# Items for Sale
items_for_sale = {
    "apple": 1.0,
    "banana": 0.5,
    "cookie": 1.5,
    "juice": 2.0,
    "toy": 3.0
}

# Show items manually (no loop)
print("\n🛒 Items available in", store_name + ":")
print("apple - $", items_for_sale["apple"])
print("banana - $", items_for_sale["banana"])
print("cookie - $", items_for_sale["cookie"])
print("juice - $", items_for_sale["juice"])
print("toy - $", items_for_sale["toy"])

# Shopping Cart
cart = []

# Add items using while loop
print("\nType the name of the item to add to your cart.")
print("Type 'done' when you are finished shopping.\n")

item = ""
while item != "done":
    item = input("Add to cart: ").lower()
    if item == "done":
        break
    elif item in items_for_sale:
        cart.append(item)
        print(item.capitalize(), "added to your cart.")
    else:
        print("Sorry, that item is not available.")

# Calculate total price
total = 0
i = 0
while i < len(cart):
    item = cart[i]
    total += items_for_sale[item]
    i += 1

# Display cart and total
print("\n🧺 Your final cart:", cart)
print("💰 Total price: $", total)
