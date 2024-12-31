
# Program that alternates lower and upper case letter on a sentence

# Get the sentence
message = input("Enter your message: ")

# Storage the sentence on a list
new_message = list(message)

# For loop through the list
for letters in range(len(new_message)):
    if letters % 2 == 0: # If the module division is 0 then the letter will be uppercase
        new_message[letters] = new_message[letters].upper()
    else:
        new_message[letters] = new_message[letters].lower() # Module division is not = 0 then letter will be lowercase
printed_message = ''.join(new_message) # New printed sentence using join removing the blank space
print(printed_message)

######################################################################################

# Program that alternates lower and upper case words on a sentence
sentence = "I am learning to code"

# Split the sentence in words so we can go through them
words_in_sentence = sentence.split()
for words in range(len(words_in_sentence)):
    if words % 2 == 0: # If the module division is 0 then the word will be lowercase
        words_in_sentence[words] = words_in_sentence[words].lower()
    else:
        words_in_sentence[words] = words_in_sentence[words].upper() # If the module division is not 0 then the word will be uppercase
printed_sentence = ' '.join(words_in_sentence) # New printed sentence using join with a space
print(printed_sentence)
