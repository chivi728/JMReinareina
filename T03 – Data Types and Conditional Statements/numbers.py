# Get the three numbers and storage into variables
number1 = int(input("Enter your first number "))
number2 = int(input("Enter your second number "))
number3 = int(input("Enter your third number "))

# Sum the three numbers and storage into a variable
sum_of_three_numbers = number1 + number2 + number3

# Storage the numbers into a list to have access to an individual number
number_list = [number1, number2, number3]

# Make the calculations and storage into variables
number1_minus_number2 = number_list[0] - number_list[1]
number3_multiply_by_number1 = number_list[2] * number_list[0]
sum_of_three_divided_by_number3 = sum_of_three_numbers / number_list[2]

# Printing the results
print(sum_of_three_numbers)
print(number1_minus_number2)
print(number3_multiply_by_number1)
print(sum_of_three_divided_by_number3)
