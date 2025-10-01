import random
# Generate a random number between 1 - 100
print ("Welcome to Haleeyah's Game")
print("The follow are the instruction")
print("Pick a number between 1 and 100, if you pick a number and it is too low, the computer will say too low and same goes for a number above the correct number")
sec = random.randint(1, 100)
attempts = 0

while True:
    guess = int(input("pick a number: "))

    attempts +=1

    if guess < sec:
        print("🔻Number Too Low, Please try again. ")
    elif guess > sec:
        print ("🔺Number too high, Please try again. ")

    else:
        print(f" The number {sec} is the correct number.")
        print(f"You did well, you got this in {attempts} attempts.")
        break