# Variables and Data Types
score = 0

# Introduction to Python
print("Welcome to the Math Quiz Game!")
print("Try to answer the following questions:")

# Questions and answers
question1 = "What is 2 + 2?"
answer1 = 4

question2 = "What is 3 * 5?"
answer2 = 15

question3 = "What is 10 - 6?"
answer3 = 4

question4 = "What is 8 / 4?"
answer4 = 2

question5 = "What is 7 + 3?"
answer5 = 10

# Asking each question individually and checking the answer
user_answer1 = int(input(question1 + " "))
if user_answer1 == answer1:
    print("Correct!")
    score += 1
else:
    print(f"Wrong! The correct answer was {answer1}.")

user_answer2 = int(input(question2 + " "))
if user_answer2 == answer2:
    print("Correct!")
    score += 1
else:
    print(f"Wrong! The correct answer was {answer2}.")

user_answer3 = int(input(question3 + " "))
if user_answer3 == answer3:
    print("Correct!")
    score += 1
else:
    print(f"Wrong! The correct answer was {answer3}.")

user_answer4 = int(input(question4 + " "))
if user_answer4 == answer4:
    print("Correct!")
    score += 1
else:
    print(f"Wrong! The correct answer was {answer4}.")

user_answer5 = int(input(question5 + " "))
if user_answer5 == answer5:
    print("Correct!")
    score += 1
else:
    print(f"Wrong! The correct answer was {answer5}.")

# Final score
print(f"Quiz Over! Your final score is {score} out of 5.")

# Asking if the user wants to play again
play_again = input("Do you want to play again? (yes/no): ").strip().lower()
if play_again == 'yes':
    # Reset score
    score = 0
    print("Try to answer the following questions:")

    # Asking the same questions again
    user_answer1 = int(input(question1 + " "))
    if user_answer1 == answer1:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {answer1}.")

    user_answer2 = int(input(question2 + " "))
    if user_answer2 == answer2:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {answer2}.")

    user_answer3 = int(input(question3 + " "))
    if user_answer3 == answer3:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {answer3}.")

    user_answer4 = int(input(question4 + " "))
    if user_answer4 == answer4:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {answer4}.")

    user_answer5 = int(input(question5 + " "))
    if user_answer5 == answer5:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! The correct answer was {answer5}.")

    # Final score after replay
    print(f"Quiz Over! Your final score is {score} out of 5.")

else:
    print("Thanks for playing! Goodbye!")
