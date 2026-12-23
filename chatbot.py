
# CodeAlpha - Basic Chatbot

def chatbot_response(message):

    message = message.lower().strip()

    if message in ["hello", "hi", "hey"]:
        return "Hello! Welcome. How can I help you?"

    elif message == "how are you":
        return "I'm doing great! Thanks for asking."

    elif message in ["what is your name", "who are you"]:
        return "I'm CodeAlpha Bot, your friendly virtual assistant."

    elif message in ["what can you do", "help"]:
        return "I can answer simple questions and chat with you."

    elif message == "good morning":
        return "Good morning! Have a wonderful day."

    elif message == "good afternoon":
        return "Good afternoon! How is your day going?"

    elif message == "good evening":
        return "Good evening! How can I assist you?"

    elif message in ["what is python", "tell me about python"]:
        return "Python is a popular programming language used for web development, automation, AI and data science."

    elif message in ["thank you", "thanks"]:
        return "You're welcome! Happy to help."

    elif message in ["what is your purpose", "your purpose"]:
        return "My purpose is to interact with users and answer predefined questions."

    elif message in ["bye", "goodbye", "exit"]:
        return "Goodbye! Have a wonderful day."

    else:
        return "Sorry, I don't understand that. Please try another message."


print("====================================")
print("       WELCOME TO CODEALPHA BOT")
print("====================================")
print("Type 'bye' to end the conversation.\n")

while True:

    user_message = input("You: ")

    response = chatbot_response(user_message)

    print("Bot:", response)

    if user_message.lower().strip() in ["bye", "goodbye", "exit"]:
        break

print("\nThank you for chatting!")