import random

# Define the questions in different categories with multiple-choice format
categories = {
    "Math": [
        ("What is 5 * 5?", {"A": 15, "B": 20, "C": 25, "D": 30}, "C"),
        ("Solve 12 / 3.", {"A": 3, "B": 4, "C": 6, "D": 8}, "B"),
    ],
    "Science": [
        ("What is H2O?", {"A": "Water", "B": "Oxygen", "C": "Carbon", "D": "Hydrogen"}, "A"),
        ("What planet is known as the Red Planet?", {"A": "Earth", "B": "Venus", "C": "Mars", "D": "Jupiter"}, "C"),
    ],
    "History": [
        ("Who was the first President of the USA?", {"A": "George Washington", "B": "Abraham Lincoln", "C": "John Adams", "D": "Thomas Jefferson"}, "A"),
        ("In which year did World War II end?", {"A": 1945, "B": 1946, "C": 1944, "D": 1943}, "A")
    ]
}

leaderboard = {}

# Function to ask questions, provide hints, and give feedback
def ask_mcq(questions):
    score = 0
    question_number = 1
    
    for question in questions:
        print(f"\nQuestion {question_number}: {question[0]}")
        choices = question[1]
        for option in choices:
            print(f"{option}: {choices[option]}")
        
        hint = input("Do you want a hint? (yes/no): ").lower()
        if hint == 'yes':
            print(f"Hint: The correct answer starts with '{question[2][0]}'")
        
        answer = input("Your answer (A/B/C/D): ").upper()
        if answer == question[2]:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect! The correct answer was {question[2]}.")
        
        question_number += 1  # Increment the question number
    return score

# Bonus round (no time limit)
def bonus_round():
    print("\nBonus round! Answer this extra question.")
    question = ("What is 50 + 50?", "100")
    
    answer = input(f"{question[0]}: ")
    if answer == question[1]:
        print("Correct! You earned a bonus point.")
        return 1
    else:
        print("Incorrect!")
    return 0

# Adaptive difficulty system
def adaptive_quiz():
    total_score = 0
    current_level = "Easy"
    rounds = 3
    
    for i in range(rounds):  # 3 rounds of questions
        print(f"\nRound {i + 1}: {current_level} level")

        if current_level == "Easy":
            questions = random.choice(list(categories.values()))[:2]
        elif current_level == "Medium":
            questions = random.choice(list(categories.values()))[1:3]
        else:
            questions = random.choice(list(categories.values()))[2:]
        
        round_score = ask_mcq(questions)  # 2 questions per round
        total_score += round_score
        
        # Adjust difficulty based on round score
        if round_score == 2 and current_level != "Hard":
            current_level = "Medium" if current_level == "Easy" else "Hard"
        elif round_score == 0 and current_level != "Easy":
            current_level = "Medium" if current_level == "Hard" else "Easy"

    # Add a bonus round
    total_score += bonus_round()
    
    print(f"\nFinal Score: {total_score}")
    return total_score

# Leaderboard system
def update_leaderboard(player_name, player_score):
    leaderboard[player_name] = player_score
    sorted_leaderboard = sorted(leaderboard.items(), key=lambda x: x[1], reverse=True)

    print("\n--- Leaderboard ---")
    rank = 1
    for player, score in sorted_leaderboard[:5]:
        print(f"{rank}. {player}: {score}")
        rank += 1

# Main function to start the quiz
def start_quiz():
    print("Welcome to the Quiz Game!")
    
    player_name = input("Enter your name: ")
    print("\nChoose a category:")
    for category in categories.keys():
        print(f"- {category}")
    
    selected_category = input("Enter category name: ")
    questions = categories.get(selected_category, categories["Math"])  # Default to Math if invalid
    
    score = adaptive_quiz()
    update_leaderboard(player_name, score)

# Start the game
start_quiz()
