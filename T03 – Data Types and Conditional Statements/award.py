# Getting the inputs and storage them into variables and make them into integers
swimming_time = int(input("Enter your swimming time in minutes "))
cycling_time = int(input("Enter your cycling time in minutes "))
running_time = int(input("Enter your running time in minutes "))
print() # Printing blank line

# Getting the total time and storage into a variable
total_time = swimming_time + cycling_time + running_time

# Printing total time
print("Your total time for your triathlon race was ",total_time, "minutes. Well done on your race.")

print() # Printing blank line

# Check the total time and running on the conditional
if total_time <=100: #total time under 100 minutes
    print("You have won a Honorary colours. Congratulations.")
elif 101 <= total_time <= 105: # Total time between or equal to 101 and 105 minutes
    print("You have won a Honorary half colours. Congratulations.")
elif 106 <= total_time <= 110: # Total time between or equal to 106 and 110 minutes
    print("You have won an Honorary scroll. Congratulations.") # Total time higher than 110 minutes
else:
    print("You have not won an award this time. Good luck for your next race.")
