name = input("Enter your name")
details = {"abandon": "To give up completely or desert.",
    "benevolent": "Kind and generous.",
    "candid": "Truthful and straightforward.",
    "diligent": "Showing care and effort in work or duties.",
    "emerge": "To come into view or become known.",
    "fragile": "Easily broken or damaged.",
    "gratitude": "The feeling of being thankful.",
    "harmony": "A pleasing arrangement of parts; agreement.",
    "ignite": "To set something on fire or begin to burn.",
    "jovial": "Cheerful and friendly.",
    "keen": "Having a sharp edge or showing enthusiasm.",
    "lament": "To express sorrow or regret.",
    "mysterious": "Difficult to understand or explain.",
    "nourish": "To feed or help grow and develop.",
    "optimistic": "Hopeful and confident about the future.",
    "precious": "Of great value or worth.",
    "quench": "To satisfy thirst or extinguish a fire.",
    "resilient": "Able to recover quickly from difficulties.",
    "sincere": "Genuine and honest.",
    "tranquil": "Calm, peaceful, and quiet.",
    "unique": "One of a kind; unlike anything else.",
    "vibrant": "Full of energy and life.",
    "wisdom": "Knowledge and good judgment.",
    "yearn": "To have a deep desire for something.",
    "zeal": "Great energy or enthusiasm in pursuit of a cause."}

print(f"Welcome to {name}'s Mini Dictionary ")
while True:
    word = input("Enter a word to look up from my dictionary, or type q to exit: ")

    if word == "q":
        print("Thanks for using my mini dictionary. Goodbye!")
        break

    elif word in details:
        print(f"{word}: {details[word]}")
    else:
        print(f"Word {word} not found in dictionary")