# === Simple Dictionary Program ===

# Step 1: Create the dictionary
my_dictionary = {
    "abandon": "To give up completely or desert.",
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
    "zeal": "Great energy or enthusiasm in pursuit of a cause."
}

# Step 2: Ask user to search for a word
print("📘 Welcome to the Mini Dictionary!")
while True:
    word = input("\nEnter a word to look up (or type 'exit' to quit): ").lower()
    
    if word == "exit":
        print("Thanks for using the dictionary. Goodbye!")
        break
    elif word in my_dictionary:
        print(f"📖 {word.capitalize()}: {my_dictionary[word]}")
    else:
        print("❌ Word not found in the dictionary.")
