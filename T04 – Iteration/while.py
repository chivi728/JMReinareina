# Getting import the method mean from statistics module
from statistics import mean
# Getting user input into a variable
number_entered = int(input("Please enter a number: "))

# List to storage user inputs
user_number_list = []

# Run the while to check the input is not 0 or -1
while number_entered != -1:
    user_number_list.append(number_entered) # If input is not 0 or -1, storage on the list
    if number_entered == 0: # If input is 0, not storage in the list and remove it from the list
        user_number_list.remove(number_entered)
        print("Zero is not valid input, choose a different one.")
    number_entered = int(input("Please enter a number: ")) # Keep asking until -1 is entered

print(f"The average of the inputs is: {mean(user_number_list)}") # Getting the average of the inputs using the mean method from the statistics module
