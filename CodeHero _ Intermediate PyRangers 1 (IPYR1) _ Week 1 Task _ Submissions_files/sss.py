

cart = []
products = {"apple": 2.5,
    "banana": 1.2,
    "milk": 3.0,
    "bread": 2.0,
    "eggs": 4.5}

while True:
    print("\n Welcome to my Shopping Cart program")
    print( "1. Add Item ")
    print("2. view Cart")
    print ("3. Remove Item")
    print ("4. Check out (Calculate total)")

    user = input("Pick a choice: ")
    if user == "1":
        print("Available product")
        for item, price in products.items():
            print(f"- {item} : ${price}")

        item = input("Enter the product name to add: ")
        if item in products:
            cart.append(item)
            print(f"{item} added to cart")
        else:
            print("Item not available")

    elif user == "2":
        if len(cart ) == 0:
            print("Empty Cart")
        else:
            print("\nYour Cart Contains")
            for item in cart:
                print(f"- {item}: $ {products[item]}")

    elif user == "3":
        if len(cart ) == 0:
            print("Empty Cart")
        else:
            print("\nYour Cart Contains")
            for item in cart:
                print(f"- {item}: $ {products[item]}")
            remove2 = input("Enter the Item you want to remove: ")
            if remove2 in cart:
                cart.remove(remove2)
                print(f"{remove2} has been removed.")

    elif user == "4":
        if len(cart ) == 0:
            print("Empty Cart")
        else:
            total = 0
            print("\n Check out")
            for item in cart:
                print(f"- {item}: $ {products[item]}")
                total += products[item]
                print(f"The total amount is: ${total}")
                print("Thanks for Shopping with us")