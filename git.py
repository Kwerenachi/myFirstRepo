
import string

while True:
    sentence = input("Enter a sentence (or type 'quit' to stop the program): ")
    if sentence.lower() == 'quit':
        print("This program has officially ended!")
        break
    
    ignore_space = input("Ignore spaces? (yes/no): ").strip().lower() == "yes"
    ignore_punctuation = input("Ignore punctuation? (yes/no): ").strip().lower() == "yes"
    if ignore_punctuation == "yes" or ignore_punctuation == "no":
        continue
    else:
        print("This is an invalid option")
    if ignore_space == "yes" or ignore_space == "no":
        continue
    else:
        print("This is an invalid option")    




    
    # Count words
    words = sentence.split()
    word_count = len(words)
    
    # Process for character counting
    processed_sentence = sentence
    if ignore_punctuation:
        processed_sentence = ''.join(char for char in processed_sentence if char not in string.punctuation)
    if ignore_space:
        processed_sentence = processed_sentence.replace(" ", "")
    
    char_count = len(processed_sentence)
    
    print(f"Word count: {word_count}")
    print(f"Character count: {char_count}")  


