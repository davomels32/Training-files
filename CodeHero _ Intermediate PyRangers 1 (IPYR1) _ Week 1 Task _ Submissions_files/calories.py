meal = {rice: 1222, egg: 18}


def add_meal(total_calories):
    while True:
        meal = input("Enter the name of the meal (or 'done' to finish): ")
        if meal.lower() == 'done':
            break

        calories = float(input(f"Enter the calories for {meal}: "))
        total_calories += calories

    return total_calories

def main():
    print("Welcome to the Calorie Counter!")
    total_calories = 0
    total_calories = add_meal(total_calories)
    print(f"\nTotal calories consumed today: {total_calories} calories")

if __name__ == "__main__":
    main()
