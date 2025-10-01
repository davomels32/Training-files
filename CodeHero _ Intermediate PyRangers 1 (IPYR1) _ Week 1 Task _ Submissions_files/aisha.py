#Simple Dictionary Program
print("Welcome to My Simple Dictionary")
dictt = {"abandon": "To give up completely or desert.",
    "benevolent": "Kind and generous.",
    "candid": "Truthful and straightforward.",
    "diligent": "Showing care and effort in work or duties.",
         "emerge": "To come into view or become known"}

#USERS ENTRY

while True:
    word = input("Enter a word you are looking for. or type done to end program: ").lower()

    if word == "done":
        print("Thanks for using my simple dictionary, Goodbye!")
        break

    elif word in dictt:
        print(f"{word} : {dictt[word]}")

    else:
        print(f"{word}, is not in the dictionary.")
