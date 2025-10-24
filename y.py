import string
print("Hello and welcome to our word and character count program")
while True:
    sentence = input("Enter a sentence (or type 'quit' to stop): ")
    if sentence.lower() == 'quit':
        print("This program has officially ended!")
        break
    
    ignore_space = input("Ignore spaces? (yes/no): ").strip().lower() 
    is_wrong = ignore_space != "yes" and ignore_space != "no"
    while is_wrong:
        print("Please enter yes or no")
        ignore_space = input("Ignore spaces? (yes/no): ").strip().lower() 
        is_wrong = ignore_space != "yes" and ignore_space != "no"
    ignore_punctuation = input("Ignore punctuation? (yes/no): ").strip().lower()
    is_wrong = ignore_punctuation != "yes" and ignore_punctuation != "no"
    while is_wrong:
        print("Please enter yes or no")
        ignore_punctuation = input("Ignore punctuation? (yes/no): ").strip().lower()
        is_wrong = ignore_punctuation != "yes" and ignore_punctuation != "no"
    
    # Count words
    words = sentence.split()
    word_count = len(words)
    
    # Process for character counting
    processed_sentence = sentence
    if ignore_punctuation == "yes":
        processed_sentence = ''.join(char for char in processed_sentence if char not in string.punctuation)
    if ignore_space == "yes":
        processed_sentence = processed_sentence.replace(" ", "")
    
    char_count = len(processed_sentence)
    
    print(f"Word count: {word_count}")
    print(f"Character count: {char_count}")  