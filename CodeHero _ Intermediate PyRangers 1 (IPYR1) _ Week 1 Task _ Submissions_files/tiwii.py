def add_calories(daily_calories, calories):
    return daily_calories + calories

def get_calories(daily_calories):
    return daily_calories

def reset_calories():
    return 0

daily_calories = 0

while True:
    print("\nCalorie Tracker Menu:")
    print("1. Add calories")
    print("2. View total calories")
    print("3. Reset calories")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    if choice == "1":
        while True:
            calories = int(input("Enter the number of calories: "))
            daily_calories = add_calories(daily_calories, calories)
            print("Calories added successfully!")

            again = input("Do you want to add more calories? (yes/no): ").lower()
            if again == "no":
                break

    elif choice == "2":
        total_calories = get_calories(daily_calories)
        print(f"Total calories consumed today: {total_calories}")

    elif choice == "3":
        daily_calories = reset_calories()
        print("Calories reset successfully.")

    elif choice == "4":
        print("Exiting the Calorie Tracker. Goodbye!")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
