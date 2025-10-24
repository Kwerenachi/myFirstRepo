import time
import random
import string

def slow_talk(text, delay=0.03):
    for letter in text:
        print(letter, end="")
        time.sleep(delay)
    print()

def random_comment():
    comments = [
        "You're doing great!",
        "This is going to be fun!",
        "Nice work so far!",
        "Let's keep going!",
        "You’ve got this!"
    ]
    return random.choice(comments)

def get_user_input(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input == "":
            slow_talk("Oops, please type something!")
        elif not all(char.isalpha() or char.isspace() for char in user_input):
            slow_talk("Please enter only letters and spaces — no numbers or symbols allowed.")
        else:
            return user_input

def ask_yes_no(prompt):
    while True:
        answer = input(prompt).strip().lower()
        if answer in ["yes", "y"]:
            return True
        elif answer in ["no", "n"]:
            return False
        else:
            slow_talk("Please answer with 'yes' or 'no'.")

def ask_choice(prompt):
    while True:
        choice = input(prompt).strip().lower()
        if choice in ["words", "characters", "both", "exit"]:
            return choice
        else:
            slow_talk("Please choose 'words', 'characters', 'both', or 'exit'.")

def count_words_and_characters(sentence, ignore_punct, ignore_space):
    text = sentence
    if ignore_punct:
        for mark in string.punctuation:
            text = text.replace(mark, "")
    if ignore_space:
        char_count = len(text.replace(" ", ""))
    else:
        char_count = len(text)
    if ignore_space:
        word_count = 1 if text else 0
    else:
        word_count = len(sentence.split())
    return word_count, char_count

def main():
    slow_talk("Hi there! 👋 Welcome to the Word Counter!")
    name = get_user_input("What's your name? ")
    slow_talk("Nice to meet you, " + name + "!")
    mood = get_user_input("How are you feeling today? ")
    slow_talk("Glad to hear that, " + name + "! " + random_comment())

    while True:
        sentence = input("\nType a sentence (or type 'exit' to quit): ").strip()
        if sentence.lower() == "exit":
            slow_talk("Goodbye, " + name + "! Have a lovely day! 🌞")
            break

        if not all(char.isalpha() or char.isspace() or char in string.punctuation for char in sentence):
            slow_talk("Please enter a proper sentence with only letters, spaces, and punctuation.")
            continue

        choice = ask_choice("Would you like to count 'words', 'characters', or 'both'? ")
        if choice == "exit":
            slow_talk("Goodbye, " + name + "! Take care! 👋")
            break

        ignore_punct = ask_yes_no("Ignore punctuation? (yes/no): ")
        ignore_space = ask_yes_no("Ignore spaces? (yes/no): ")

        word_count, char_count = count_words_and_characters(sentence, ignore_punct, ignore_space)

        slow_talk("\nHere’s what I found:")
        if choice == "words":
            print("→ Word count:", word_count)
        elif choice == "characters":
            print("→ Character count:", char_count)
        else:
            print("→ Word count:", word_count)
            print("→ Character count:", char_count)

        again = ask_yes_no("\nWould you like to try another sentence? (yes/no): ")
        if not again:
            slow_talk("Alright, " + name + "! Thanks for using the Word Counter! 😊")
            break

main()