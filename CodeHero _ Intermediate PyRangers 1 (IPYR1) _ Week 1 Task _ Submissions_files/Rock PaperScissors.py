import random

# Initialize scores
user_score = 0
computer_score = 0

# Options for the game
options = ["rock", "paper", "scissors"]

print("Welcome to Rock, Paper, Scissors!")
print("Type 'exit' to quit the game at any time.")

while True:
    # Get user input
    user_choice = input("Enter your choice (rock, paper, scissors): ").lower()

    # Check if the user wants to exit
    if user_choice == "exit":
        print("Thanks for playing!")
        print(f"Final Scores: You - {user_score}, Computer - {computer_score}")
        break

    # Validate user input
    if user_choice not in options:
        print("Invalid choice. Please select rock, paper, or scissors.")
        continue

    # Computer makes a random choice
    computer_choice = random.choice(options)

    # Print choices
    print(f"You chose: {user_choice}")
    print(f"Computer chose: {computer_choice}")

    # Determine the winner
    if user_choice == computer_choice:
        print("It's a tie!")
    elif user_choice == "rock":
        if computer_choice == "scissors":
            print("You win! Rock beats scissors.")
            user_score += 1
        else:
            print("You lose! Paper beats rock.")
            computer_score += 1
    elif user_choice == "paper":
        if computer_choice == "rock":
            print("You win! Paper beats rock.")
            user_score += 1
        else:
            print("You lose! Scissors beat paper.")
            computer_score += 1
    elif user_choice == "scissors":
        if computer_choice == "paper":
            print("You win! Scissors beat paper.")
            user_score += 1
        else:
            print("You lose! Rock beats scissors.")
            computer_score += 1

    # Display current scores
    print(f"Scores: You - {user_score}, Computer - {computer_score}\n")
