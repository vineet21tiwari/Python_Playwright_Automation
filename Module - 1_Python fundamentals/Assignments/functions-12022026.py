# def welcome(name):
#     print("Welcome to "+name+"!")
# welcome("Mrudula")
#
# # # A function is a reusable block of code that perform specific tasks
# #
# # # print("welcome Aman")
# # # print("welcome Rahul")
# # # print("Welcome Raj")
# #
# # # def functionName(input):
# # #     //code of function
# # #         // return output
# #
# # # no input and no output
# # def greet():
# #     print("welcome to the python")
# #
# # def welcome(name, course):
# #     print("Welcome , " + name + "! to the " + course + " course")
# #
# # welcome("John","c++")
# # welcome("Raj","Java")
# # #####################################################################################################################
#
# # Takes the student name from the user and takes maths, science and english marks and then create a function to calculate percentage
# # def calculate_percentage(maths,science,english):
# #     total = maths + science + english
# #     percentage = (total * 100)/300
# #     return percentage
# #
# # ans = calculate_percentage(40,89,54)
# # print("the percentage of student1 is : ",ans ,"%")
# # print("the percentage is : ",calculate_percentage(40,89,54) ,"%")
# # print("the percentage is : ",calculate_percentage(60,39,44) ,"%")
# def calculator(num1, num2):
#     return 0
#
# def addition(num1,num2):
#     total = num1 + num2
#     return total
#
# def subtraction(num1, num2):
#     total = num1 - num2
#     return total
#
# def multiplication(num1, num2):
#     total = num1 * num2
#     return total
#
# def division(num1, num2):
#     total = num1 / num2
#     return total
#
#
# print("Addition of two numbers:",addition(5,6))
# print("Subtraction of two numbers:",subtraction(58,69))
# print("Multiplication of two numbers:",multiplication(5,6))
# print("Division of two numbers:",round(division(333,7),2))


# Calculte Gross salary,Tax and Net salary
# calculate_in_hand_salary(total_salary, tax)
#
# Rules:
# - calculate_salary() returns basic salary + bonus.
# - calculate_tax() returns 10% of total salary.
# - calculate_in_hand_salary() returns salary after tax.
# Call them in sequence.
# Create three functions:
# calculate_salary(basic_salary, bonus)
def calculate_gross_salary(grosssalary, bonus):
    gross_salary_total = grosssalary + bonus
    return gross_salary_total
# calculate_tax(total_salary,tax)
def calculate_tax(gross_salary,tax):
        tax_total=(gross_salary*10)/100
def calculate_net(gross_salary,tax):
        net_salary_total=gross_salary-tax
        return net_salary_total
print()
