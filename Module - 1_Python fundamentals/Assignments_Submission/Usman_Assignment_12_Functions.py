# SCENARIO
# parameter
# argument
# input
# A training portal should display a personalized welcome
# message for every learner without repeating
# the same print logic.
# Your program must:
# a. Take the learner name and course name from the user.
# b. Create greet_student(name, course) with two parameters.
# c. Inside the function, print a welcome message using both values.
# d. Call the same function for the user-entered values and then call it once more with your own test
# values
# from unittest import result
from functools import total_ordering

name = input(print('please enter name of Student:'))
course = input(print('Please enter the course name student taken:'))
print(course)
print(name)
def greet_student(name,course):
    print(f'Hello {name}, welcome to {course}!')

greet_student(name,course)
greet_student('usman','Teradata')

# SCENARIO
# if / elif
# return
# operator
# A small calculator must perform one operation selected
# by the user and return the calculated result.
# Your program must:
# a. Create calculate(a, b, operator).
# b. Support +, -, * and / using if / elif.
# c. For division, first check that b is not 0.
# d. Return the calculated value instead of printing it inside the function.
# e. Take both numbers and operator from the user,
# call the function, and print the returned result


print('please enter two numbers and a operator')
a=int(input(print('please enter a number:',)))
b=int(input(print('please enter b number:')))
operator=input(print('please enter operator:'))
result = 0
def calculate(a,b,operator):
    if operator=='+':
     result= a+b
     print('The result of a+b is', result)
     return result
    elif  operator=='-':
        result= a-b
        print('The result of a-b is ',result)
        return result
    elif operator=='*':
     result= a*b
     print('The result of a*', 'b', 'is', result)
     return result
    else:
     print('please enter valid operator"+,- or *')

# calculate(a,b,operator)

Ans = calculate(a,b,operator)
print(Ans)

# SCENARIO
# keyword arguments
# type hints
# An employee directory normally uses QA as the role and Hyderabad as the city, but callers should be
# able to override either value.
# Your program must:
# a. Create employee_profile(name: str, role: str = "QA", city: str = "Hyderabad") -> str.
# b. Return one formatted summary string from the function.
# c. Call it once using only the required name argument.
# d. Call it again by overriding the role.
# e. Call it a third time using keyword arguments in a different order

employee_profile ={'name': 'kamal', 'role':  "QA", 'city': "Hyderabad"}

# SCENARIO
# tuple unpacking
# conditions
# A school wants one function to calculate a complete result
# from three subject marks.
# Your program must:
# a. Create calculate_result(maths, science, english).
# b. Calculate total and average.
# c. Return result as "Pass" when average >= 40, otherwise "Fail".
# d. Return total, average and result together from the same function.
# e. Receive the three returned values
# in separate variables and print a clean summary

maths = int(input(print('Please enteer maths matks:')))
science = int(input(print('Please enter science matks:')))
english = int(input(print('Please enter english matks:')))

def calculate_result (maths, science, english):
   total = (maths + science + english)
   average_grade = total/3
   print(average_grade)
   if average_grade > 40:
       print('The average grade is>40 so student is PASS', average_grade)
       result = 'PASS'
   else:
       print('The average grade is<40 so student is FAIL', average_grade)
       result = 'FAIL'

       return result,total,average_grade

