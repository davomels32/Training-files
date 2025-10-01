age = int (input("Enter your age: "))
if age <= 12:
    print("You are a child")
elif age >= 13:
    print ("You are a teenager")
elif age >= 20 and age <= 29:
    print("You area young adult")
else:
    print("You are an adult")


year = int(input("Enter a year: "))


if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")