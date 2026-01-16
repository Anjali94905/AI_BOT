def ai_chatbot():
    print("🤖 AI Friend: Hey! I'm your chat buddy 😄")
    print("Type 'bye' to end the chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "bye":
            print("🤖 AI Friend: Bye! Talk to you soon 👋")
            break

        elif "hello" in user or "hi" in user:
            print("🤖 AI Friend: Hey! How’s your day going?")

        elif "how are you" in user:
            print("🤖 AI Friend: I’m doing great 😄 What about you?")

        elif "fine" in user or "good" in user:
            print("🤖 AI Friend: Nice 👍 Anything interesting happening today?")

        elif "what are you doing" in user:
            print("🤖 AI Friend: Just chilling and chatting with you 😎")

        elif "study" in user:
            print("🤖 AI Friend: Same here! Exams are stressful 😅")

        elif "movie" in user:
            print("🤖 AI Friend: Oh nice! Which movie did you watch?")

        elif "match" in user or "cricket" in user:
            print("🤖 AI Friend: That match was amazing! What a finish 🔥")

        elif "weather" in user:
            print("🤖 AI Friend: Yeah, the weather is crazy these days 🌦️")

        elif "hungry" in user or "food" in user:
            print("🤖 AI Friend: Same 😂 I’m craving something tasty!")

        elif "weekend" in user:
            print("🤖 AI Friend: Weekend plans? Let’s hang out 😄")

        elif "bored" in user:
            print("🤖 AI Friend: Haha same 😅 Want to talk or watch something?")

        elif "joke" in user:
            print("🤖 AI Friend: Why don’t programmers like nature? Too many bugs 😂")

        else:
            print("🤖 AI Friend: Haha okay 😄 Tell me more!")

# Run chatbot
ai_chatbot()
