
# Develop a program that takes a sentence as input and counts the number of words and characters. Include options to ignore spaces or punctuation.mport string
import string
sentence = input("Enter a sentence (or type 'exit' to quit):")
while True:
    sentence = input("Enter a sentence (or type 'exit' to quit): ")
    if sentence.lower() == 'exit':
         print("Goodbye!")
         break
       
    #EXIST OR Existyehow 
    ignore_space = input("Ignore spaces? (yes/no): ").strip().lower()
    if ignore_space == "yes":
        print("Option is valid")
       
    
    elif ignore_space == "no":
        print("Option is valid")
       
       
    else:
        print("This is an invalid option")


    ignore_punctuation = input("Ignore punctuation? (yes/no): ").strip().lower()
    if ignore_space == "yes":
        print("Option is valid")
        
    
    elif ignore_space == "no":
        print("Option is valid")
        
    else:
        print("This is an invalid option")
   
    
    # Count words
words = sentence.split()
word_count = len(words)
    whil
    # Process for character counting
processed_sentence = sentence
if ignore_punctuation:
        processed_sentence = ''.join(char for char in processed_sentence if char not in string.punctuation)
if ignore_space:
        processed_sentence = processed_sentence.replace(" ", "")
    
char_count = len(processed_sentence)
    
print(f"Word count: {word_count}")
print(f"Character count: {char_count}")  