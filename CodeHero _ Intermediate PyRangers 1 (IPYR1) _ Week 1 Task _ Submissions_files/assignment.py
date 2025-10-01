import random


def quiz_game():
    questions = {
        "History": [
            ("Who was the first President of the United States?", "A",
             ["A. George Washington", "B. Thomas Jefferson", "C. Abraham Lincoln", "D. John Adams"]),
            ("In which year did World War II end?", "B", ["A. 1943", "B. 1945", "C. 1950", "D. 1939"]),
        ],
        "Science": [
            ("What is the chemical symbol for water?", "C", ["A. H2", "B. O2", "C. H2O", "D. CO2"]),
            ("Which planet is known as the Red Planet?", "A", ["A. Mars", "B. Jupiter", "C. Venus", "D. Saturn"]),
        ],
        "Literature": [
            ("Who wrote 'Romeo and Juliet'?", "D",
             ["A. Charles Dickens", "B. Mark Twain", "C. J.K. Rowling", "D. William Shakespeare"]),
            ("Which novel features the character 'Sherlock Holmes'?", "A",
             ["A. A Study in Scarlet", "B. Dracula", "C. Frankenstein", "D. Moby-Dick"]),
        ]
    }

    while True:
        print("\nQuiz Categories:")
        for i, category in enumerate(questions.keys(), 1):
            print(f"{i}. {category}")

        choice = input("Select a category (1/2/3) or 'q' to quit: ")
        if choice.lower() == 'q':
            break

        category_keys = list(questions.keys())
        if choice.isdigit() and 1 <= int(choice) <= len(category_keys):
            category = category_keys[int(choice) - 1]
            score = 0
            for question, correct_answer, options in questions[category]:
                print(f"\n{question}")
                for option in options:
                    print(option)
                answer = input("Your answer (A/B/C/D): ").upper()
                if answer == correct_answer:
                    print("Correct! ✅")
                    score += 1
                else:
                    print("Oops! Try again next time. ❌")
            print(f"\nFinal Score: {score}/{len(questions[category])}")
        else:
            print("Invalid choice! Try again.")


def word_scramble_game():
    words = {
        "Animals": ["elephant", "giraffe", "kangaroo", "penguin"],
        "Countries": ["canada", "brazil", "france", "germany"],
        "Fruits": ["banana", "strawberry", "pineapple", "mango"]
    }

    while True:
        print("\nWord Scramble Categories:")
        for i, category in enumerate(words.keys(), 1):
            print(f"{i}. {category}")

        choice = input("Select a category (1/2/3) or 'q' to quit: ")
        if choice.lower() == 'q':
            break

        category_keys = list(words.keys())
        if choice.isdigit() and 1 <= int(choice) <= len(category_keys):
            category = category_keys[int(choice) - 1]
            word = random.choice(words[category])
            scrambled = list(word)
            random.shuffle(scrambled)
            scrambled_word = ''.join(scrambled)

            print(f"\nUnscramble this word: {scrambled_word}")
            attempts = 3
            while attempts > 0:
                guess = input("Your guess: ").lower()
                if guess == word:
                    print("Well done! 🎉")
                    break
                else:
                    attempts -= 1
                    print(f"Incorrect! Attempts left: {attempts}")
            if attempts == 0:
                print(f"The correct word was: {word}")
        else:
            print("Invalid choice! Try again.")


def main():
    while True:
        print("\n1. Play Quiz Game\n2. Play Word Scramble Game\n3. Exit")
        choice = input("Select an option: ")
        if choice == "1":
            quiz_game()
        elif choice == "2":
            word_scramble_game()
        elif choice == "3":
            print("Thanks for playing! Goodbye!")
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
