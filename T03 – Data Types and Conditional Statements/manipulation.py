# Ask the user to tap a sentence
str_manip = input("Write a sentence here ")
str_manip_length = len(str_manip)
print (str_manip_length)

# Finding the last character using the -1 index
str_manip_last_charecter = str_manip[-1]
print (str_manip_last_charecter)

# Replace the last character and print it out
str_manip_new = str_manip.replace(str_manip_last_charecter, "@")
print (str_manip_new)

# Printing the last three characters using the -3 and printing in reverse order using the ::1
print(str_manip[-3:][::-1])

# Extracting the first 3 characters and the last 2.
# Storage them in one variable where both are concatenated and print the result
str_manip_first_three_charecters = str_manip[:3]
str_manip_last_two_charecters = str_manip[-2:]
lastsentence = str_manip_first_three_charecters + str_manip_last_two_charecters
print (lastsentence)



