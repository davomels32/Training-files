# Function to select a meal from the menu
def select_meal_from_menu():
    while True:
        choice = input("Enter your choice: ")

        if not choice.isdigit():
            print("Invalid input. Please enter a number.")
            continue

        choice = int(choice)

        if choice == 25:
            break
        elif choice == 1:
            return "Burger", 300
        elif choice == 2:
            return "Pizza", 500
        elif choice == 3:
            return "Salad", 200
        elif choice == 4:
            return "Fries", 100
        elif choice == 5:
            return "Soda", 50
        elif choice == 6:
            return "Hot Dogs", 150
        elif choice == 7:
            return "Chicken", 250
        elif choice == 8:
            return "Steak", 400
        elif choice == 9:
            return "Ice cream", 200
        elif choice == 10:
            return "Cake", 300
        elif choice == 11:
            return "Cookies", 150
        elif choice == 12:
            return "Pancakes", 200
        elif choice == 13:
            return "Waffles", 150
        elif choice == 14:
            return "Oatmeal", 100
        elif choice == 15:
            return "Yogurt", 50
        elif choice == 16:
            return "Milk", 100
        elif choice == 17:
            return "Eggs", 150
        elif choice == 18:
            return "Bacon", 200
        elif choice == 19:
            return "Sausage", 250
        elif choice == 20:
            return "Pasta", 300
        elif choice == 21:
            return "Rice", 200
        elif choice == 22:
            return "Noodles", 150
        elif choice == 23:
            return "Bread", 100
        elif choice == 24:
            return "Stew", 250
        else:
            print("Invalid choice. Please try again.")

# Function to calculate total calories
def calculate_total_calories(meals):
    total_calories = sum(calorie_count for _, calorie_count in meals)
    return total_calories

# Function to show calories intake and provide feedback
def show_calories_intake(total_calories):
    print("You ate a total of", total_calories, "calories today.")
    if total_calories < 1500:
        print("You need to eat more to maintain a healthy weight.")
    elif total_calories < 2000:
        print("You are doing a great job maintaining a healthy weight.")
    else:
        print("You are eating too much. You need to watch your calorie intake.")

# Main function to run the program
def main():
    print("Welcome to the Calorie Counter!")
    print("Enter your meals for today.")
    
    meal_count = input("How many meals did you have today? ")

    if not meal_count.isdigit():
        print("Invalid input. Please enter a number.")
        return

    meal_count = int(meal_count)

    # Collect meal information
    meals = []
    for i in range(1, meal_count + 1):
        print(f"Meal {i}:")
        meal = select_meal_from_menu()
        if meal is not None:
            meals.append(meal)

    total_calories = calculate_total_calories(meals)
    # Display total calories and analysis
    print("\nDaily Calorie Intake Summary")
    print(f"Total Calories Consumed: {total_calories}")
    show_calories_intake(total_calories)

# Execute the main function
if __name__ == "__main__":
    main()
