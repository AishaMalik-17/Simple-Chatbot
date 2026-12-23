def get_response(message):
    
    msg = message.lower().strip()
    if "hello" in msg or msg in ("hi", "hey"):
        return "Hi!"
    elif "how are you" in msg:
        return "I'm fine, thanks!"
    elif "your name" in msg:
        return "I'm CodeBot, a simple Python chatbot."
    elif "help" in msg:
        return "Try saying: hello, how are you, your name, or bye."
    elif "bye" in msg:
        return "Goodbye!"
    else:
        return "Sorry, I don't understand that."


print("CodeBot: Hi! Type 'bye' to exit.")

while True:
    user = input("You: ")
    reply = get_response(user)
    print("CodeBot:", reply)
    if "bye" in user.lower():
        break

