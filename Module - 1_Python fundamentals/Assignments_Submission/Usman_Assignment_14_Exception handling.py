# Safe Age Input [ValueError]
# Ask the user to enter an age and convert it to an integer.
# If the user enters text such as twenty, the program
# should not crash. Handle the expected exception and print a meaningful message. Use else to print the valid age
# and finally to print Program completed.
# Hint: Think about the exception raised by int("twenty").
from functools import total_ordering

try:
    age=int(input(print('please enter your age:')))
except ValueError:
    print('please enter your valid age')

# Student Result Processor - Multiple Exceptions [ValueError / ZeroDivisionError /
# IndexError]
# Create subjects = ["Maths", "Science", "English"].
# Take student name, marks, total marks and a subject
# number (0-2). Select the subject using the list and calculate percentage.
# Handle each likely exception separately.
# Use else for the successful result and finally for a message that
# must always run.
# Hint: Possible situations: text instead of numeric marks,
# total marks = 0, subject index outside 0-2, and an
# unexpected normal runtime exception
try:
    subjects = ["Maths", "Science", "English"]
    input(print('please enter Students Name:'))
    total_marks=0
    for subject in subjects:
        a=int(input(print('please enter your subject number:valid 0,1,2:')))
        subjects[a]=int(input (print('please enter marks obtained in',subjects[a])))
    total_marks=subjects[0]+subjects[1]+subjects[2]

except  ValueError:
    print('please enter your valid marks:')
except  IndexError:
    print('please enter your valid choice in 0,1,2:')


# Shopping Bill Calculator [Multiple except]
# Take product price, quantity and discount percentage.
# Calculate total, discount amount, final amount and final
# cost per item. Handle invalid numeric input and division by
# zero using separate except blocks. Add a generic
# Exception as error handler at the end. Print the final
# bill only from else and print Bill processing completed from
# finally.
# Hint: Per-item cost requires division by quantity

