def chatbot():
    print("Chatbot: Hello! Type 'bye' to exit.\n")
    while True:
        user_input = input("You: ").lower().strip()
        if user_input in ["hello", "hi", "hey"]:
            print("Chatbot: Hi!")
        elif user_input in ["how are you", "how are you?"]:
            print("Chatbot: I'm fine, thanks!")
        elif user_input in ["what is your name", "who are you"]:
            print("🤖 Chatbot: I am a simple rule-based chatbot.")
        elif user_input in ["help", "what can you do"]:
            print("🤖 Chatbot: I can respond to greetings and simple questions!")
        elif user_input in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! 👋")
            break
        else:
            print("🤖 Chatbot: Sorry, I don't understand that.")
chatbot()