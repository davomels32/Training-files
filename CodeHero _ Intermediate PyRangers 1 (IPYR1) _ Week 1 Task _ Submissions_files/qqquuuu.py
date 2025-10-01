#Basic Quiz Program

#This is the Question Session
quiz = [
    {"question" : "What is the capital of Canada",
     "answer": "Ottawa"},
    {"question": "How many provinces does Canada have?",
     "answer": "10"},
    {
        "question": "What is the capital of France?",
        "answer": "Paris"
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "answer": "Shakespeare"
    },
    {
        "question": "What is the largest planet in our Solar System?",
        "answer": "Jupiter"
    },
    {
        "question": "What is the chemical symbol for water?",
        "answer": "H2O"
    },
    {
        "question": "In which continent is the Sahara Desert located?",
        "answer": "Africa"
    }


]


#Initialize the Score
print ("-------- Welcome to my Quiz game-----------")
score = 0
print ("------------------------------------------------------------------------\n")

# Ask Questions
for i, q in enumerate (quiz, start=1):
    print (f"Question {i} :{q['question']}")
    user = input("Your answer is: ").lower().strip()

    #Checking for the result
    if user == q['answer'].lower():
        print(f"The answer {user} is correct")
        score+=1
    else:
        print(f"{user} is wrong.")


print("@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@")
print(f"Quiz Completed! Your Score is : {score}/ {len(quiz)}")

