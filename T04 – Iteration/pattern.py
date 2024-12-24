# The number of rows in the top half. 4 rows for the second half
rows_patter = 5
for i in range(1, 2 * rows_patter):  # Running the loop from i=1 until 9 because (2*rows_pattern)
    if i <= rows_patter: # First 5 rows as i is less or equal than 5
        print("*" * i)
    else:
        print("*" * (2 * rows_patter - i)) # Decrease number of * on the second rows of the pattern
