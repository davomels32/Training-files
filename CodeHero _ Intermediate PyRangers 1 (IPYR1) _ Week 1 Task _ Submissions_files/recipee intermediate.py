import os

# === File Setup ===
DATA_FILE = "recipes.txt"

# === Recipe Storage ===
recipes = {}

# === Load from File ===
def load_recipes():
    if not os.path.exists(DATA_FILE):
        return

    with open(DATA_FILE, "r") as file:
        lines = file.readlines()

    name = ""
    ingredients = []
    steps = []
    stage = ""

    for line in lines:
        line = line.strip()
        if line.startswith("Recipe:"):
            name = line.replace("Recipe:", "").strip()
        elif line.startswith("Ingredients:"):
            ingredients = [i.strip() for i in line.replace("Ingredients:", "").split(",")]
            stage = "ingredients"
        elif line == "Steps:":
            steps = []
            stage = "steps"
        elif line == "===":
            if name:
                recipes[name] = {"ingredients": ingredients, "steps": steps}
            name = ""
            ingredients = []
            steps = []
            stage = ""
        else:
            if stage == "steps":
                steps.append(line)

# === Save to File ===
def save_recipes():
    with open(DATA_FILE, "w") as file:
        for name, data in recipes.items():
            file.write(f"Recipe: {name}\n")
            file.write("Ingredients: " + ", ".join(data["ingredients"]) + "\n")
            file.write("Steps:\n")
            for step in data["steps"]:
                file.write(step + "\n")
            file.write("===\n")

# === Functions ===

def add_recipe():
    name = input("Enter recipe name: ").title()
    if name in recipes:
        print("❌ Recipe already exists.")
        return

    ingredients = input("Enter ingredients (separated by commas): ").split(",")
    ingredients = [item.strip() for item in ingredients]

    steps = []
    print("Enter preparation steps (type 'done' to finish):")
    while True:
        step = input(f"Step {len(steps) + 1}: ")
        if step.lower() == "done":
            break
        steps.append(step)

    recipes[name] = {
        "ingredients": ingredients,
        "steps": steps
    }
    save_recipes()
    print(f"✅ '{name}' recipe added successfully!\n")


def view_all_recipes():
    if not recipes:
        print("📭 No recipes saved yet.")
    else:
        print("📘 Recipes:")
        for name in recipes:
            print(f"- {name}")


def view_recipe_details():
    name = input("Enter recipe name to view: ").title()
    if name in recipes:
        print(f"\n🍽️ {name}")
        print("\nIngredients:")
        for ing in recipes[name]["ingredients"]:
            print(f"- {ing}")
        print("\nSteps:")
        for i, step in enumerate(recipes[name]["steps"], start=1):
            print(f"{i}. {step}")
    else:
        print("❌ Recipe not found.")


def search_recipe():
    keyword = input("Enter keyword to search: ").lower()
    matches = [name for name in recipes if keyword in name.lower()]
    if matches:
        print("🔍 Found recipes:")
        for name in matches:
            print(f"- {name}")
    else:
        print("❌ No matching recipes found.")


def edit_recipe():
    name = input("Enter the recipe name to edit: ").title()
    if name not in recipes:
        print("❌ Recipe not found.")
        return

    print("\nWhat would you like to edit?")
    print("1. Ingredients")
    print("2. Steps")
    choice = input("Enter choice (1/2): ")

    if choice == "1":
        new_ingredients = input("Enter new ingredients (comma-separated): ").split(",")
        recipes[name]["ingredients"] = [i.strip() for i in new_ingredients]
        print("✅ Ingredients updated.")
    elif choice == "2":
        new_steps = []
        print("Enter new steps (type 'done' to finish):")
        while True:
            step = input(f"Step {len(new_steps) + 1}: ")
            if step.lower() == "done":
                break
            new_steps.append(step)
        recipes[name]["steps"] = new_steps
        print("✅ Steps updated.")
    else:
        print("❌ Invalid option.")

    save_recipes()


def delete_recipe():
    name = input("Enter recipe name to delete: ").title()
    if name in recipes:
        confirm = input(f"Are you sure you want to delete '{name}'? (yes/no): ").lower()
        if confirm == "yes":
            del recipes[name]
            save_recipes()
            print(f"✅ '{name}' deleted.")
        else:
            print("❌ Deletion cancelled.")
    else:
        print("❌ Recipe not found.")


# === Menu ===
def show_menu():
    while True:
        print("\n=== Recipe Manager ===")
        print("1. Add New Recipe")
        print("2. View All Recipes")
        print("3. View Recipe Details")
        print("4. Search Recipe")
        print("5. Edit Recipe")
        print("6. Delete Recipe")
        print("7. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_recipe()
        elif choice == "2":
            view_all_recipes()
        elif choice == "3":
            view_recipe_details()
        elif choice == "4":
            search_recipe()
        elif choice == "5":
            edit_recipe()
        elif choice == "6":
            delete_recipe()
        elif choice == "7":
            print("👋 Exiting Recipe Manager. Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.")


# === Start the Program ===
load_recipes()
show_menu()
