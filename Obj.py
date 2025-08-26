import random
import openai
import os

# Set your OpenAI API key here
openai.api_key = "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"

class Character:
    def __init__(self, name, personality):
        self.name = name
        self.personality = personality

# Full character list (Season 1 + Season 2)
contestants = [
    Character("Magazine", "Loves attention, spreads rumors, dramatic"), #Example character, put character and personality in this format

]

def get_character_response(name, personality, prompt):
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"You are {name}, a contestant in an object show. Your personality is: {personality}"},
            {"role": "user", "content": prompt}
        ]
    )
    return response["choices"][0]["message"]["content"]

def intro_all_characters():
    print("\n🎉 Contestant Introductions 🎉\n")
    for character in contestants:
        intro = get_character_response(character.name, character.personality, "Introduce yourself to the host and other contestants.")
        print(f"{character.name}: {intro}")

    input("\n🎤 The contestants have introduced themselves. Press Enter to talk to them...")

    host_message = input("\n🎤 What would you like to say to the contestants?\n> ")
    for character in contestants:
        reply = get_character_response(character.name, character.personality, host_message)
        print(f"{character.name}: {reply}")

if __name__ == "__main__":
    intro_all_characters()
