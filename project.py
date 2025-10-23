#Develop a program that takes a sentence as input and counts the number of words and characters. Include options to ignore spaces or punctuation.
import string

while True:
    sentence = input(" Enter a sentence (or type 'exit' to quit):  ")
if sentence.lower() == 'exit':
    print("Goodbye!")
    break

ignore_space = input("Ignore spaces ? (yes/no):").strip().lower() == "yes"
ignore_punctuation =   input("Ignore punctuation ? (yes/no):").strip().lower() == "yes"
words = sentence.split()
word_count = len(words)
processed_sentence = sentence
if ignore_spaces: 
   processed_sentence= processed_sentence.replace("", "")
if ignore_punctuation:
    processed_sentence = ''.join(char for char in processed_sentence if char not in string.punctuation)

    char_count = len(processed_sentence)

    print(f" Word count: {word_count}")
    print(f"Character count: {char_count}")  

