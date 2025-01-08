
# Program that takes a number of students and write a student Id into a txt file

num_student = int(input("How many students are yuo registering? "))

counter = 0 # Counter initialize to 0
with open("reg_form.txt", "w") as file:
    for i in range(num_student): # For loop through the number of students
        student_id = input("Please enter the student ID: ") # Student ID
        counter += 1 # Increment counter +1
        file.write(student_id + "\n") # write the ID into the file
        file.write("----------------------\n")
