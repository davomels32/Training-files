
#Shopping Cart Program
cart = [] #this will help us to store all product we pick in the online store
products = {"apple" : 2,
            "banana": 2.5,
            "bread": 7,
            "eggs": 2.9,
            "milk": 5}
while True:
    print("\n--- Welcome to my Online store ---")
    print("1. Add Item")
    print("2. View Item")
    print ("3. Remove Item")
    print ("4. Check out (calculate total)")
    print("5. Exit")

    user = input("Please select an option from the menu above 1 to 5: ")

    if user == "1":
        print("==== Available Products ====")
        print(products)

        item = input("Enter the product name they want: ")
        if item in products:
            cart.append(item)
            print(f"{item} added to cart")
        else:
            print("Product not available in store or out of stock.")

    elif user == "2":
        if not cart:
            print("Cart Empty")
        else:
            print("\n Your Cart contains")
            print(cart)

    elif user == "3":
        print("\n Your Cart contains")
        print(cart)
        rem = input("Enter the item you want to remove: ")
        cart.remove(rem)
        print(f"The item {rem} has been removed. ")
    elif user == "4":
        if not cart:
            print("Cart is empty")
        else:
            total = 0
            print(cart)
            for item in cart:
                print(f"- {item} : $ {products[item]}")
                total += products[item]
                print(f"the total amount is : ${total}")

    elif user == "5":
        print("Thanks for logging in, bye.....")
        break

    else:
        print("You entered an invalid option, please select an option from 1 to 5")


