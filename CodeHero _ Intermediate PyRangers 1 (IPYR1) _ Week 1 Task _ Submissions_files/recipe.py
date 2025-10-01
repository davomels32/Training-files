class Recipe:
    def __init__(self, name, ingredients, instructions):
        self.name = name
        self.ingredients = ingredients
        self.instructions = instructions

    def __str__(self):
        return f"{self.name}: {', '.join(self.ingredients)}"

class RecipeManager:
    def __init__(self):
        self.recipes = []

    def add_recipe(self, recipe):
        self.recipes.append(recipe)

    def search_recipes_by_ingredient(self, ingredient):
        matching_recipes = [recipe for recipe in self.recipes if ingredient.lower() in [i.lower() for i in recipe.ingredients]]
        return matching_recipes

    def generate_meal_plan(self, num_meals):
        import random
        meal_plan = random.sample(self.recipes, min(num_meals, len(self.recipes)))
        return meal_plan

    def save_recipes_to_file(self, filename):
        with open(filename, 'w') as file:
            for recipe in self.recipes:
                file.write(f"{recipe.name},{','.join(recipe.ingredients)},{recipe.instructions}\n")

    def load_recipes_from_file(self, filename):
        with open(filename, 'r') as file:
            for line in file:
                name, ingredients, instructions = line.strip().split(',')
                recipe = Recipe(name, ingredients.split(','), instructions)
                self.add_recipe(recipe)
        if not self.recipes:
            print("No recipe data found.")

def main():
    recipe_manager = RecipeManager()

    # Load recipes from file
    filename = 'recipes.txt'
    recipe_manager.load_recipes_from_file(filename)

    while True:
        print("\nRecipe Manager Menu:")
        print("1. Add Recipe")
        print("2. Search Recipes by Ingredient")
        print("3. Generate Meal Plan")
        print("4. Save Recipes to File")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter recipe name: ")
            ingredients = input("Enter ingredients (comma-separated): ").split(',')
            instructions = input("Enter instructions: ")
            recipe = Recipe(name, ingredients, instructions)
            recipe_manager.add_recipe(recipe)
        elif choice == "2":
            ingredient = input("Enter ingredient to search for: ")
            matching_recipes = recipe_manager.search_recipes_by_ingredient(ingredient)
            if matching_recipes:
                print("Matching Recipes:")
                for recipe in matching_recipes:
                    print(recipe)
            else:
                print("No recipes found with that ingredient.")
        elif choice == "3":
            num_meals = int(input("Enter the number of meals for the meal plan: "))
            meal_plan = recipe_manager.generate_meal_plan(num_meals)
            print("Meal Plan:")
            for index, recipe in enumerate(meal_plan, 1):
                print(f"Meal {index}: {recipe.name}")
        elif choice == "4":
            recipe_manager.save_recipes_to_file(filename)
            print("Recipes saved to file.")
        elif choice == "5":
            recipe_manager.save_recipes_to_file(filename)
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
