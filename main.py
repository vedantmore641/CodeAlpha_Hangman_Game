def get_reply(message):
    """Return a predefined reply based on the user's message."""
    message = message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif message == "how are you":
        return "I'm fine, thanks! How are you?"
    elif message in ("what is your name", "your name"):
        return "I'm CodeAlpha Bot, a simple Python chatbot."
    elif message in ("help", "what can you do"):
        return "You can say hello, ask how I am, or say bye."
    elif message in ("bye", "exit", "quit"):
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can answer."

def run_chatbot():
    print("=== Welcome to CodeAlpha Basic Chatbot ===")
    print("Type 'help' for examples or 'bye' to end the chat.")

    while True:
        user_message = input("You: ")
        reply = get_reply(user_message)
        print("Bot:", reply)

        if user_message.strip().lower() in ("bye", "exit", "quit"):
            break

if __name__ == "__main__":
    run_chatbot()
