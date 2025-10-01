import random
sec_num = random.randint(1, 100)
attempts = 0
score = 0
name = input("Enter your Game name")
print(f" Welcome to {name} Game")
print("Please pick a number between 1 and 100")

while True:
    guess = int(input("Please enter a number between 1 and 100: "))
    attempts+=1

    if guess < sec_num:
        print("Too low! Try again..............")
        score -=1

    elif guess > sec_num:
        print("Too high! Please Try again.")
        score -=1
    else:
        print (f"You are correct, the secreate number is {guess}")
        score+=1
        print(f" My score is {score}, I did this in {attempts}")
        break



