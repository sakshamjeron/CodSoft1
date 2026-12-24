
import random
import re


def reset_memory(memory):
    memory["last_topic"] = ""


def get_response(user_message, memory):

    user_message = user_message.lower().strip()
    words = re.findall(r"\b[\w']+\b", user_message)

    last_topic = memory.get("last_topic", "")

    # Follow-up conversation
    if last_topic == "happy":
        memory["last_topic"] = ""
        return random.choice([
            "HEHE! That's wonderful! Anya is happy for you! 💗",
            "WAKU WAKU! Anya is proud of you!",
            "Yay! Tell Anya more about it!"
        ])

    elif last_topic == "sad":
        memory["last_topic"] = ""
        return random.choice([
            "Anya hopes things get better! 💗",
            "Don't give up! Anya believes in you!",
            "Anya is here for you!"
        ])

    # Morning greetings
    elif "morning" in words:
        return random.choice([
            "GOOD MORNING!! Waku waku! ☀️",
            "Rise and shine! Anya hopes you have a lovely day!",
            "Morning! Did you eat breakfast? 💗"
        ])

    # Night greetings
    elif "night" in words:
        return random.choice([
            "Good night! Sweet dreams! 💗",
            "Hehe! Don't stay awake too late!",
            "Anya says good night! Sleep well!"
        ])

    # General greetings
    elif any(word in words for word in ["hello", "hi", "hey", "heya"]):
        return random.choice([
            "HEHE! Hello! Waku waku! 💗",
            "Anya is happy to see you!",
            "HEY HEY! You came back! 😆"
        ])

    # Goodbye
    elif "bye" in words or "goodbye" in words:
        reset_memory(memory)
        return "Bye bye! Anya will miss you! 💗"

    # Name
    elif "name" in words:
        return random.choice([
            "Anya! My name is Anya! Hehe! 💗",
            "I'm Anya! The cutest girl ever!",
            "Anya Forger! Waku waku!"
        ])

    # How are you?
    elif "how" in words and "you" in words:
        return "Anya is doing great! How about you?"

    # Feelings
    elif any(word in words for word in ["sad", "unhappy", "upset", "lonely"]):
        memory["last_topic"] = "sad"
        return "Oh no! Why are you feeling this way? Tell Anya! 🥺"

    elif any(word in words for word in ["happy", "excited", "great"]):
        memory["last_topic"] = "happy"
        return "Waku waku! Why are you so happy? Tell Anya! 😆"

    # Peanuts
    elif "peanut" in words or "peanuts" in words:
        return random.choice([
            "PEANUTS?! ANYA LOVES PEANUTS! 🥜",
            "WAKU WAKU! PEANUTS ARE THE BEST!",
            "Anya would choose peanuts over anything!"
        ])

    # Food
    elif any(word in words for word in ["food", "eat", "hungry"]):
        return "Anya is hungry too! Let's eat something! 🥜"

    # School
    elif any(word in words for word in ["school", "exam", "study"]):
        return "School mission! Anya wishes you good luck!"

    # Family
    elif any(word in words for word in ["family", "mom", "dad"]):
        return "Anya loves her family! 💗"

    # Friendship
    elif "friend" in words:
        return "Anya wants to be your best friend! 💗"

    # Spy missions
    elif any(word in words for word in ["spy", "mission", "secret"]):
        return "MISSION ACCEPTED! Agent Anya is ready!"

    # Jokes
    elif "joke" in words or "funny" in words:
        return random.choice([
            "Why did the spy cross the road? To find out the secret on the other side! Hehe!",
            "What do you call a sleeping spy? A secret sleeper! Hehehe!",
            "Anya tried to keep a secret... but her face told everything!"
        ])

    # Compliments
    elif any(word in words for word in ["cute", "beautiful", "pretty", "adorable"]):
        return "HEH?! Anya is blushing! Thank you! 💗"

    # Thanks
    elif "thanks" in words or "thank" in words:
        return "Hehe! You're welcome! 💗"

    # Apologies
    elif "sorry" in words:
        return "It's okay! Anya forgives you! 💗"

    # Favourite things
    elif "favorite" in words or "favourite" in words:
        return "PEANUTS! Obviously! 🥜"

    # Help
    elif "help" in words:
        return "Anya can talk, tell jokes, discuss peanuts and go on secret missions!"

    # Default
    else:
        return random.choice([
            "Heh? Anya doesn't understand that yet!",
            "Waku waku! Tell Anya something else!",
            "Anya is thinking... but nothing came to mind!",
            "Can you say that in another way? Hehe!"
        ])


# Terminal testing
if __name__ == "__main__":

    memory = {"last_topic": ""}

    print("ANYA: Waku waku! Welcome! 💗")

    while True:
        user_input = input("YOU: ")

        print("ANYA:", get_response(user_input, memory))

        if user_input.lower().strip() in ["bye", "goodbye"]:
            break
