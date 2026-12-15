def chatbot(msg):
    msg = msg.lower()

    if "hello" in msg or "hi" in msg:
        return "Hello! How can I help you?"
    elif "how are you" in msg:
        return "I am fine. Thank you!"
    elif "your name" in msg:
        return "I am an AI Chatbot."
    elif "who created you" in msg:
        return "I was created using Python."
    elif "python" in msg:
        return "Python is a programming language."
    else:
        return "Sorry, I don't understand."

print("Welcome to AI Chatbot!")

while True:
    msg = input("You: ")

    if msg.lower() == "bye":
        print("Goodbye!")
        break

    print("Bot:", chatbot(msg))
