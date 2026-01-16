def chatbot():
    print("AI Bot: Hello! Type 'exit' to quit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "exit":
            print("AI Bot: Goodbye!")
            break
        elif "hello" in user_input:
            print("AI Bot: Hello! How can I help you?")
        elif "password" in user_input:
            print("AI Bot: Use strong and unique passwords.")
        elif "bank" in user_input:
            print("AI Bot: Never share your bank details.")
        else:
            print("AI Bot: Sorry, I don’t understand.")

chatbot()
