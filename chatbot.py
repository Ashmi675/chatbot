# chatbot.py

def chatbot():
    print("🤖 Hi! I'm ChatBot — your friendly assistant.")
    print("Type 'bye' anytime to exit.\n")

    while True:
        user_input = input("You: ").lower()

        if user_input in ["hi", "hello", "hey"]:
            print("Bot: Hello there! How can I help you today?")

        elif "how are you" in user_input:
            print("Bot: I'm doing great, thanks for asking! How about you?")

        elif "your name" in user_input:
            print("Bot: I'm ChatBot, created to chat with you using Python 😊")

        elif "help" in user_input:
            print("Bot: Sure! You can ask me about my name, how I feel, or just say hello!")

        elif "bye" in user_input or "exit" in user_input:
            print("Bot: Goodbye! Have a wonderful day 👋")
            break

        elif "weather" in user_input:
            print("Bot: I can't check the weather yet, but it's always sunny in Python ☀️")

        elif "age" in user_input:
            print("Bot: I’m timeless — I was created just now in this script!")

        else:
            print("Bot: Sorry, I didn’t quite understand that. Try asking something else!")

if __name__ == "__main__":
    chatbot()
