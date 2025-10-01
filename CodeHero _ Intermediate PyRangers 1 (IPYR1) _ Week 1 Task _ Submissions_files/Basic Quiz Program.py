# Basic Quiz Program

# === Questions and Answers ===
quiz_questions = [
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

# === Initialize Score ===
score = 0

print("Welcome to the Quiz Game!")
print("---------------------------\n")

# === Ask Each Question ===
for i, q in enumerate(quiz_questions, start=1):
    print(f"Question {i}: {q['question']}")
    user_answer = input("Your answer: ").strip()

    # Check if the answer is correct (case-insensitive)
    if user_answer.lower() == q["answer"].lower():
        print("✅ Correct!\n")
        score += 1
    else:
        print(f"❌ Incorrect. The correct answer was: {q['answer']}\n")

# === Final Score ===
print("---------------------------")
print(f"Quiz Completed! Your score: {score}/{len(quiz_questions)}")
