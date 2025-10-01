
secret_number = 7  # You can change this number as needed
score = 0
# User keeps guessing until they get it right
while True:

    guess = int(input("Guess a number between 1 and 20: "))

    if guess > secret_number:
        print("Too high!")
    elif guess < secret_number:
        print("Too low!")
    else:
        print("You got it!")
        score+=1
        print(score)
