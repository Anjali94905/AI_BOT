import time

friend_a = [
    "Hey bro!",
    "How are you?",
    "What are you doing today?",
    "Did you watch the match yesterday?",
    "That was awesome 😄",
    "Let’s meet this weekend."
]

friend_b = [
    "Hey!",
    "I’m good, what about you?",
    "Just studying a bit.",
    "Yes! It was amazing.",
    "Totally agree 😂",
    "Sure, sounds good!"
]

print("WhatsApp Chat Simulation\n")

for a, b in zip(friend_a, friend_b):
    print("Friend A:", a)
    time.sleep(1)
    print("Friend B:", b)
    time.sleep(1)

