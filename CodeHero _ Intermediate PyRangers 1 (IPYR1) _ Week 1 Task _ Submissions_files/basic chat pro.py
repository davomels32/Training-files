# Introduction to Python

# Variables and Data Types
user_name = input("Hello! What's your name? ")

# Lists and Data Structures
greetings = [
    "Hi there, ",
    "Hello, ",
    "Hey, ",
    "Greetings, ",
    "Welcome, "
]

# Choose a random greeting from the list
import random
greeting = random.choice(greetings)

# Greet the user
print(greeting + user_name + "! How can I help you today?")

# Chatbot loop (to keep the conversation going)
while True:
    user_input = input("> ")

    # Simple responses based on user input
    if "how are you" in user_input.lower():
        print("I'm just a bunch of code, but I'm doing great! How about you?")
    elif "bye" in user_input.lower() or "exit" in user_input.lower():
        print("Goodbye, " + user_name + "! Have a great day!")
        break
    else:
        print("That's interesting! Tell me more.")
