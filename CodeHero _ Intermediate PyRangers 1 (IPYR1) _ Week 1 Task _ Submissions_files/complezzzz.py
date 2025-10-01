price = float (input("Enter total price: "))
if price >=100 :
    discount = price * 0.1
    total_price = price - discount
    print (f"The total price is: {total_price}")
elif price >=50 :
    discount = price * 0.05
    total_price = price - discount
    print (f"The total price is: {total_price}")
else:
    print("You are not qualified for a discount, buy products of up to $50 and above")
    print(f"Your total is {price}")