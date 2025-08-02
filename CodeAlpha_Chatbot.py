
print("Chatbot: Hello! Type something to begin. Type 'bye' to exit.")

while True:
    message = input("You: ").lower()

    if message == "hello":
         print("Chatbot: Hi!")
    elif message == "how are you":
        print("Chatbot: I'm fine, thanks!")
    elif message == "what's your name":
        print("Chatbot: I'm just a simple chatbot.")
    elif message == "bye":
        print("Chatbot: Goodbye!")
        break
    else:
        print("Chatbot: I don't understand that.")

