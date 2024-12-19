#ask the user to tap a sentence

str_manip = input("Write a sentence here ")
str_manip_length = len(str_manip)
print (str_manip_length)

#finding the last charecter using the -1 index
str_manip_last_charecter = str_manip[-1]
print (str_manip_last_charecter)

#replace the last character and print it out
str_manip_new = str_manip.replace(str_manip_last_charecter, "@")
print (str_manip_new)

#printing the last tree charecters using the -3 and printing in reverse order unsing the ::1
print(str_manip[-3:][::-1])

#extracting the first 3 characters and the last 2.
#storage them en one variable where both are concatenated and print the result
str_manip_first_three_charecters = str_manip[:3]
str_manip_last_two_charecters = str_manip[-2:]
lastsentence = str_manip_first_three_charecters + str_manip_last_two_charecters
print (lastsentence)



