# # A function is a reusable block of code that perform specific tasks
#
# # print("welcome Aman")
# # print("welcome Rahul")
# # print("Welcome Raj")
#
# # def functionName(input):
# #     //code of function
# #         // return output
#
# # no input and no output
# def greet():
#     print("welcome to the python")
#
# def welcome(name, course):
#     print("Welcome , " + name + "! to the " + course + " course")
#
# welcome("John","c++")
# welcome("Raj","Java")
# #####################################################################################################################



# Takes the student name from the user and takes maths, science and english marks and then create a function to calculate percentage
# def calculate_percentage(maths,science,english):
# #     total = maths + science + english
# #     percentage = (total * 100)/300
# #     return percentage
# #
# # ans = calculate_percentage(40,89,54)
# # print("the percentage of student1 is : ",ans ,"%")
# # print("the percentage is : ",calculate_percentage(40,89,54) ,"%")
# # print("the percentage is : ",calculate_percentage(60,39,44) ,"%")

# return : it sends the result from the function back to whoever called the function
# def student(name, course="Python"):
#     print("Name:", name)
#     print("Course:", course)
#
# student("John")
# student("Michael","Playwright")

# def calculate(a:int,b:int)->tuple[int,int]:
#     total = a + b
#     difference = a - b
#
#     return total, difference
# print(calculate(1,2))
# a,b = calculate(1,2)
# print(a)
# print(b)
###############################################################################################################################

# Create three functions:
# calculate_salary(basic_salary, bonus)
# calculate_tax(total_salary)
# calculate_in_hand_salary(total_salary, tax)
#
# Rules:
# - calculate_salary() returns basic salary + bonus.
# - calculate_tax() returns 10% of total salary.
# - calculate_in_hand_salary() returns salary after tax.
# Call them in sequence.
# total = 14000
# bonus = 543
# def calculate_tax(total):
#     return total*0.1
# def calculate_in_handSalary(total,tax):
#     in_hand = total - tax
#     return in_hand
# def calculate(basic_salary, bonus):
#     total = basic_salary + bonus
#     tax = calculate_tax(total)
#     return calculate_in_handSalary(total,tax)
#
# print(calculate(total, bonus))
# # print(total)  ----> error because its a local scope , we cannot access this outside calculate function
# #scope : means where a variable can be accessed or used in our program

# count = 10
#
# def increase():
#     global count
#     count = count + 1
# increase()
# print(count)

# x = 100
#
# def test():
#     x = 50
#     print(x)
#
# test()
# print(x)
# ################################################################
# balance = 10000
#
# def deposit(amount):
#     new_balance = balance + amount
#     return new_balance
#
# updated_balance = deposit(5000)
#
# print("Updated Balance:", updated_balance)
# print("Original Balance:", balance)

# Which variable is global?
# Which variables are local?
# Is the original balance changed?
# What is updated_balance?
#################################################################################################
#
# def calculate():
#     result = 20 + 30
#
# result = calculate()
#
# print(result)

# Assignment 11: Q8
# A student profile stores subject-wise marks inside a nested dictionary.
# Your program must:
# a. Create student = {"name": "Aman", "marks": {"maths": 90, "science": 85, "english": 78}}.
# b. Print the student name and each subject mark using nested dictionary access.
# c. Calculate total and average marks.
# d. Find the highest subject mark manually by looping through student["marks"].
# e. Print the subject name that has the highest mark.
# contacts = {"Aman": 9001, "Rahul": 9002, "Priya": 9003, "Neha": 9004}
student = {"name": "Aman", "marks": {"maths": 90, "science": 85, "english": 78}}
print(student.get("name"))
print(student["marks"]["maths"])
print(student["marks"]["science"])
print(student["marks"]["english"])
total = 0
for mark in student["marks"].values():
    total = total + mark

average = total / len(student["marks"])
print(average)
print(total)















