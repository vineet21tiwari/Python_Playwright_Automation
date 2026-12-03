# Dictionary patterns to remember
# student = {"name": "Aman", "marks": 85}
# student["name"] - access a value
# student.get("email", "Not Available") - safe access
# student["city"] = "Hyderabad" - add or update
# for key, value in student.items(): - loop through pairs
# A dictionary loop gives keys by default.
# A list of dictionaries is common for real-world records
from itertools import product

from Tools.scripts.summarize_stats import TOTAL

# PART A - DICTIONARY BASIC
# Student Profile Builder
# SCENARIO
# A school wants to store one student profile using meaningful
# field names instead of separate variables.
# Your program must:
# a. Create a dictionary with name = "Aman", age = 17, city = "Hyderabad" and marks = 82.
# b. Print only the student name, city and marks using dictionary keys.
# c. Add a new key called "result" with value "Pass".
# d. Update marks from 82 to 88 and print the final dictionary

studntprfl = {
"name": "Aman",
"age" : 17,
"City": "Hyderabad",
'Marks':82}
print(studntprfl)
print(studntprfl["name"])
print(studntprfl["age"])
print(studntprfl["City"])
studntprfl["result"]="PASS"
studntprfl["Marks"]=88
print(studntprfl)

# Product Information Checker
# SCENARIO
# An online store stores one product record and some optional
# information may be missing.
# Your program must:
# a. Create a dictionary with product = "Laptop", price = 55000 and stock = 8.
# b. Print the product and price normally using keys.
# c. Check whether the key "brand" exists using the membership operator.
# d. Use get() to read "brand" and display "Not Available" when the key is missing.
# e. Add brand = "Lenovo" and print the updated dictionary.

product_lst = {'product' : "Laptop", 'price' : 55000, 'stock' : 8}
prod_kys = product_lst.keys()
prod_vlus = product_lst.values()
print(product_lst)
print(prod_kys)
print(prod_vlus)
for key in prod_kys:
    if key=='brand':
        print('Brand key is present in product_lst')
    else:
        print('Brand key is not present in product_lst')
        # product_lst.get('brand','Not Available') dont know why this is not working
product_lst['brand']='Lenovo'
print(product_lst)

# Employee Record Update
# update()
# pop()
# len()
# SCENARIO
# HR needs to correct an employee record after the
# employee changes location and receives a salary
# revision.
# Your program must:
# a. Create employee = {"name": "Rahul", "salary": 45000, "city": "Pune"}.
# b. Use update() to change salary to 52000 and city to "Hyderabad".
# c. Add department = "Engineering".
# d. Remove the city key using pop().
# e. Print the final dictionary and total
# number of remaining key-value pairs

employee_lst = {"name": "Rahul", "salary": 45000, "city": "Pune"}
print(employee_lst)
employee_lst["salary"]=500000
print(employee_lst)
employee_lst.update({"salary" :520000})
employee_lst.update({"city" :'Hyderabad'})
print(employee_lst)
employee_lst["Department"]='Engineering'
print(employee_lst)
employee_lst.pop("city")
print(employee_lst,'Number of key value sets are:',len(employee_lst))

# Dictionary Explorer
# keys()
# values()
# items()
# loop
# SCENARIO
# A debugging tool needs to inspect everything stored inside a user profile.
# Your program must:
# a. Create a dictionary containing username, email, age and city.
# b. Print all keys using keys().
# c. Print all values using values().
# d. Use items() with a loop to print every key and value in the format key : value.
# e. Count how many key-value pairs are stored

usr_prfl ={'username' : "Aman", "email" : "amantenali@gmail.com", "age" : 22, "city" : 'Tenali'}
print(usr_prfl)
prfl_keys=usr_prfl.keys()
print(prfl_keys)
prfl_vals=usr_prfl.values()
print(prfl_vals)
print(usr_prfl.items())
for key,value in usr_prfl.items():
    # print(key,':',value)
    print(key,':',value,end=' ')
print('Number of key-value pairs are:',len(usr_prfl))

# PART B - DICTIONARY + CONDITIONS + LOOPS
# Q5-Q7
# Student Pass-Fail Profile
# if/else
# dictionary values
# conditions
# SCENARIO
# A result system stores one student and must derive
# the result from the marks stored in the dictionary.
# Your program must:
# a. Create student = {"name": "Priya", "marks": 76}.
# b. Read marks from the dictionary and print Pass if marks are at least 40, otherwise Fail.
# c. Add the calculated result back into the dictionary using the key "result".
# d. If marks are 75 or above, also add grade = "Distinction"; otherwise add grade = "Regular".
# e. Print the final student dictionary

student_dict = {
    "name": "Aman",
    "Marks" : 71,
}

print(student_dict)
student_dict1 = student_dict.copy()
for key,value in student_dict.items():
    if student_dict['Marks']>40 and student_dict['Marks']>75:
        print('Student is passed in Distinction:',value,end=' ')
        student_dict1['result']='pass'
        student_dict1['grade']='Distinction'
    elif student_dict['Marks']>40 and student_dict['Marks']<75:
        print('Student is Passed with Average Marks:',value,end=' ')
        student_dict1['result']='pass'
        student_dict1['grade'] = 'Average Marks'
    else:
        print('Student is Failed :',value,end=' ')
        student_dict1['result']='fail'
print(student_dict1)
print(student_dict)

# Monthly Expense Dictionary
# SCENARIO
# A person stores monthly spending categories in one dictionary and wants a quick expense summary.
# Your program must:
# a. Use expenses = {"rent": 15000, "food": 6000, "travel": 2500, "internet": 1000}.
# b. Loop through the dictionary and print each category with its amount.
# c. Calculate the total expense manually using a loop.
# d. Find and print every category whose amount is greater than 3000.
# e. Print how many categories cost more than 3000

expenses = {"rent": 15000, "food": 6000, "travel": 2500, "internet": 1000}
TOTAL_EXPENSES = 0
Cstgrtr =0
for key,value in expenses.items():
    print(key,':',value,end=' ')
    TOTAL_EXPENSES+=value
    if value >3000:
        Cstgrtr+=1
        print(key,':',value,end=' ')
print(TOTAL_EXPENSES)
print('Number of Categories which costs More than 3000 are:',Cstgrtr)

# Search a Dictionary by Value
# values()
# items()
# search
# break
# SCENARIO
# A small contact record stores people and phone numbers. The program should search by phone
# number.
# Your program must:
# a. Use contacts = {"Aman": "9001", "Rahul": "9002", "Priya": "9003", "Neha": "9004"}.
# b. Ask the user to enter a phone number to search.
# c. Loop through key-value pairs and print the matching person name
# when the number is found.
# d. Use break after the match is found.
# e. If no matching number exists, print "Contact Not Found"

contacts = {"Aman": 9001, "Rahul": 9002, "Priya": 9003, "Neha": 9004}
nmbr = print(int(input('PLease Enter 4 digit Contact Number :')))
for key,value in contacts.items():
    print(value,nmbr,)
    if nmbr==value:
        print(key,'Contact number is found in contacts:',value,end=' ')
        break
    else:
        print('Contact number is not found:',value,end=' ')

# PART C - NESTED DICTIONARIES
# Q8-Q9
# 8
# Nested Student Marks
# nested dictionary
# access
# average
# SCENARIO
# A student profile stores subject-wise marks inside a nested dictionary.
# Your program must:
# a. Create student = {"name": "Aman", "marks": {"maths": 90, "science": 85, "english": 78}}.
# b. Print the student name and each subject mark using nested
# dictionary access.
# c. Calculate total and average marks.
# d. Find the highest subject mark manually by looping through student["marks"].
# e. Print the subject name that has the highest mark

student = {"name": "Aman", "marks": {"maths": 90, "science": 85, "english": 78}}
print(student.keys())
print(student.values())
for key,value in student.items():
