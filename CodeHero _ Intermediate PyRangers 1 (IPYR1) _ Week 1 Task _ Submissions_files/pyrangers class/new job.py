# Creating a dictionary with 30 words and their meanings
words_dictionary = {
    "abundance": "a very large quantity of something",
    "benevolent": "well-meaning and kindly",
    "candid": "truthful and straightforward; frank",
    "diligent": "having or showing care and conscientiousness in one's work",
    "empathy": "the ability to understand and share the feelings of another",
    "facetious": "treating serious issues with deliberately inappropriate humor",
    "gregarious": "fond of company; sociable",
    "harmony": "agreement or concord",
    "impartial": "treating all rivals or disputants equally; fair and just",
    "jovial": "cheerful and friendly",
    "keen": "having or showing eagerness or enthusiasm",
    "lucid": "expressed clearly; easy to understand",
    "meticulous": "showing great attention to detail; very careful and precise",
    "novel": "new or unusual in an interesting way",
    "optimistic": "hopeful and confident about the future",
    "pragmatic": "dealing with things sensibly and realistically",
    "quaint": "attractively unusual or old-fashioned",
    "resilient": "able to withstand or recover quickly from difficult conditions",
    "serene": "calm, peaceful, and untroubled",
    "tenacious": "not readily relinquishing a position, principle, or course of action",
    "ubiquitous": "present, appearing, or found everywhere",
    "vivid": "producing powerful feelings or strong, clear images in the mind",
    "witty": "showing or characterized by quick and inventive verbal humor",
    "xenial": "hospitable, especially to visiting strangers or guests",
    "youthful": "having the qualities of youth; vigorous and energetic",
    "zealous": "having or showing zeal; passionate",
    "ambiguous": "open to more than one interpretation",
    "brisk": "active, fast, and energetic",
    "courageous": "not deterred by danger or pain; brave",
    "dynamic": "characterized by constant change, activity, or progress"
}


# User input to look up a word
print("Welcome to the Mini Dictionary!")
print("You can look up the meaning of any of the 30 words.")
w = input("Enter a word: ").lower()

# Display the meaning or an error message if the word isn't found
if w in words_dictionary:
    print(f"The meaning of '{w}' is: {words_dictionary[w]}")
else:
    print("Sorry, that word is not in the dictionary.")
