# 🧠 Basic Quiz Program - 

print("🎮 Welcome to the Basic Quiz Game!")
player_name = input("Please enter your name: ")
print(f"👋 Hi, {player_name}! Let's start the quiz.\n")

score = 0

# Question 1
print("❓ What is the capital of France?")
answer1 = input("Your answer: ").lower().strip()
if answer1 == "paris":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Paris\n")

# Question 2
print("❓ Which planet is known as the Red Planet?")
answer2 = input("Your answer: ").lower().strip()
if answer2 == "mars":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Mars\n")

# Question 3
print("❓ What is the largest mammal in the world?")
answer3 = input("Your answer: ").lower().strip()
if answer3 == "blue whale":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Blue Whale\n")

# Question 4
print("❓ Who wrote 'Romeo and Juliet'?")
answer4 = input("Your answer: ").lower().strip()
if answer4 == "shakespeare":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Shakespeare\n")

# Question 5
print("❓ What is the boiling point of water in degrees Celsius?")
answer5 = input("Your answer: ").lower().strip()
if answer5 == "100":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: 100\n")

# Question 6
print("❓ What gas do plants absorb from the atmosphere?")
answer6 = input("Your answer: ").lower().strip()
if answer6 == "carbon dioxide":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Carbon Dioxide\n")

# Question 7
print("❓ Who painted the Mona Lisa?")
answer7 = input("Your answer: ").lower().strip()
if answer7 == "leonardo da vinci":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Leonardo da Vinci\n")

# Question 8
print("❓ What is the largest ocean on Earth?")
answer8 = input("Your answer: ").lower().strip()
if answer8 == "pacific ocean":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Pacific Ocean\n")

# Question 9
print("❓ How many continents are there?")
answer9 = input("Your answer: ").lower().strip()
if answer9 == "7" or answer9 == "seven":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: 7\n")

# Question 10
print("❓ What is the chemical symbol for gold?")
answer10 = input("Your answer: ").lower().strip()
if answer10 == "au":
    print("✅ Correct!\n")
    score += 1
else:
    print("❌ Incorrect! The correct answer is: Au\n")

# Final score
print(f"🎉 Quiz complete! {player_name}, your final score is {score} out of 10.")
