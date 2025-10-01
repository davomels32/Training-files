print("Hello! I'm a chatbot. How can I help you today?")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["hi", "hello"]:
        print("Chatbot: Hello! How are you?")
    elif user_input.lower() in ["how are you?", "how are you doing?"]:
        print("Chatbot: I'm just a bunch of code, but I'm doing great! How about you?")
    elif user_input.lower() == "what is your name?":
        print("Chatbot: I am a chatbot created by a Python programmer.")
    elif user_input.lower() == "bye":
        print("Chatbot: Goodbye! Have a nice day!")
        break
    else:
        print("Chatbot: I'm sorry, I don't understand that. Can you please ask something else?")
