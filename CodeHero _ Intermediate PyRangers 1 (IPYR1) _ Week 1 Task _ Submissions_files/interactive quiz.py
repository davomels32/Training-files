import random


def display_categories():
    categories = {
        "History": [
            ("Who was the first President of the United States?", "A",
             {"A": "George Washington", "B": "Abraham Lincoln", "C": "Thomas Jefferson", "D": "John Adams"}),
            ("In which year did World War II end?", "C", {"A": "1943", "B": "1944", "C": "1945", "D": "1946"})
        ],
        "Science": [
            ("What is the chemical symbol for water?", "B", {"A": "HO", "B": "H2O", "C": "O2", "D": "CO2"}),
            ("What planet is known as the Red Planet?", "A", {"A": "Mars", "B": "Venus", "C": "Jupiter", "D": "Saturn"})
        ],
        "Literature": [
            ("Who wrote 'Romeo and Juliet'?", "D",
             {"A": "Charles Dickens", "B": "Jane Austen", "C": "Mark Twain", "D": "William Shakespeare"}),
            ("What is the name of the fictional detective created by Arthur Conan Doyle?", "C",
             {"A": "Hercule Poirot", "B": "Miss Marple", "C": "Sherlock Holmes", "D": "Sam Spade"})
        ]
    }
    return categories


def ask_question(question, correct_answer, choices):
    print("\n" + question)
    for option, answer in choices.items():
        print(f"{option}: {answer}")

    user_answer = input("Your answer (A, B, C, or D): ").strip().upper()

    if user_answer == correct_answer:
        print("Correct! ✅")
        return 1
    else:
        print(f"Oops! ❌ The correct answer was {correct_answer}: {choices[correct_answer]}")
        return 0


def quiz_game():
    categories = display_categories()

    while True:
        print("\nChoose a Quiz Category:")
        for i, category in enumerate(categories.keys(), 1):
            print(f"{i}. {category}")

        choice = input("Enter the number of your choice: ").strip()

        try:
            category_name = list(categories.keys())[int(choice) - 1]
        except (IndexError, ValueError):
            print("Invalid choice. Please try again.")
            continue

        print(f"\nYou selected: {category_name}")
        questions = categories[category_name]
        random.shuffle(questions)  # Shuffle questions for variety

        score = 0
        for question, correct_answer, choices in questions:
            score += ask_question(question, correct_answer, choices)

        print(f"\nYour final score: {score}/{len(questions)}")
        if score == len(questions):
            print("You're a quiz master! 🏆")
        elif score >= len(questions) // 2:
            print("Well done! 🎉")
        else:
            print("Better luck next time! 💪")

        play_again = input("Do you want to play again? (yes/no): ").strip().lower()
        if play_again != "yes":
            print("Thanks for playing! 👋")
            break


if __name__ == "__main__":
    quiz_game()
