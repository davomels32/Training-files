questions = [
    {
        "question": "What is the capital of France?",
        "answer": "Paris"
    }

]

score = 0

print("Welcome to the General Knowledge Quiz!")
print("Please select the correct option (A, B, C, or D) for each question.")



user_answer = input("Your answer: ").upper()
if user_answer == questions['answer']:
    print("Correct!")
    score += 1
else:
    print("Incorrect!")


print("\nQuiz Complete!")

