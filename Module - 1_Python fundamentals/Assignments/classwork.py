# # # # for i in range(1,101):
# # # #     if i>22:
# # # #         break
# # # #     print (i,end= " ")
# # # i=0
# # # for i in range(101,302):
# # #     if i==213:
# # #         break
# # # print("Student Found:", i)
# # #
# # # num=10
# # # while num>=0:
# # #     print(num)
# # #     num=num-1
# # # Multiples of 5 from 5 to 50:
# # # num=5
# # # while num%5==0:
# # #     print (num)
# # #     num=num+1
# #
# # # num=2
# # # count=0
# # # while num<=50:
# # #     if num%2==0:
# # #         count=count+1
# # #     num+=1
# # #     print(num)
# #
# # #
# # # sum=0
# # # num=int(input("enter the Number"))
# # # while num !=0:
# # #     sum=sum+num
# # #     num=int(input("enter the Number"))
# # # print("Total",sum)
# #
# # #Sum of the Number and Count the Number
# # # num=int(input("enter the Number"))
# # # sum=0
# # # count=0
# # # while num>0:
# # #     last_digit=num%10
# # #     sum+=last_digit
# # #     num=num//10
# # #     count+=1
# # # print("Sum",sum)
# # # print("Count",count)
# #
# # # #Reverse of the Number
# # # num=int(input("enter the Number:"))
# # # reverse=0
# # # while num>0:
# # #     last_digit=num%10
# # #     reverse=reverse*10+last_digit
# # #     print(last_digit,end="")
# # #     num=num // 10
# #
# # #find the last index position for the string
# #
# # # string=input("Enter a string: ")
# # # last_index_pos=len(string)-1
# # # print(last_index_pos)
# #
# #
# #
# # # text=input("Enter the String:")
# # # for i in range(0,len(text)+1):
# # #     print(i,text[i])
# # #    # print(len(text))
# # #
# # # count=0
# # # text='Mrudula'
# # # for i in range(0,len(text)):
# # #     if text[i]=='u':
# # #         count+=1
# # # print(count)
# # #
# # #
# # # #find how many Vowels and Consonants in a straing
# # #
# # # text='this i playwright class'
# # # vowel=0
# # # consonant=0
# # # for i in text:
# # #     if i=='a' or i=='e' or i=='i' or i=='o' or i=='u':
# # #         vowel+=1
# # #     elif i != " ":
# # #         consonant+=1
# # # print("Vowel Count:" ,vowel)
# # # print("Consonant Count:",consonant)
# # # #===============================11/10/2026================================
# # # startsWith/endsWith ---Method
# # # url="https://www.google.com"
# # # file_name=test.jpeg
# # # if url.startswith("http"):
# # #     print("correc")
# # # if file_name.endswith(".jpeg"):
# # #     print("correct file")
# # # isalpha()--->check for alphabets
# # # isalnum--->check for alphabets and numbers
# # # isspace ---> if space
# #
# # # Take name from the user ,Remove unwanted spaces,convert to lower,check if text is more than 5 char and
# # # name=input("Enter your name:")
# # # print(name.strip)
# # # # if name.strip()== "":
# # # #     print("Entered name has spaces:")
# # # # else:
# # # #     print(name)
# # # new_text=name.lower()
# # # print(new_text)
# # # if len(new_text)>5:
# # #     print("Text is more than 5 char long")
# # # if new_text=="admin" or new_text=="root":
# # #     print("Username cant be Admin/root")
# #
# # #
# # # password=input("Enter your password:")
# # # if len(password)>=8:
# # #     print("Password is more than 8 char long")
# # # if password.upper()=="":
# # #     print("Password is empty")
# #
# #
# # #=========================Assignment 8 Question:14==========================
# # full_name = input("Enter your full name: ")
# # full_name = full_name.strip()
# #
# # full_name = full_name.title()
# #
# # if full_name != "":
# #     name_valid = True
# # else:
# #     name_valid = False
# #
# # username = input("Enter your username: ")
# # username = username.strip().lower()
# #
# # if len(username) >= 5 and username not in ["admin", "root", "system"] and username.isalnum():
# #     username_valid = True
# # else:
# #     name_valid = False
# #
# # email = input("Enter your email address: ")
# # email = email.strip().lower()
# # if "@" in email and "." in email:
# #     email_valid = True
# #
# #     at_positon = email.find("@")
# #     email_username = email[:at_positon]
# # else:
# #     email_valid = False
# #     email_username = "Not available"
# #
# # if email.endswith("@gmail.com"):
# #     gmail_account = True
# # else:
# #     gmail_account = False
# #
# # password = input("Enter your password: ")
# # has_uppercase = False
# # has_lowercase = False
# # has_digits = False
# # has_special = False
# #
# # for i in password:
# #     if i.isupper():
# #         has_uppercase = True
# #     elif i.islower():
# #         has_lowercase = True
# #     elif i.isdigit():
# #         has_digits = True
# #     elif i in "@#$!":
# #         has_special = True
# #
# # if len(password) >= 8 and has_uppercase and has_lowercase and has_digits and has_special:
# #     password_valid = True
# # else:
# #     password_valid = False
#
#
#
#
#
#
#
#
#
# # #=============11/13/2026=====================================
# # marks=[30,50,60,70,20]
# # pass_count=0
# # fail_count=0
# # for mark in marks:
# #     if mark>40:
# #         pass_count+=1
# #     else:
# #         fail_count+=1
# # print("Pass count",pass_count)
# # print("Fail Count",fail_count)
#
# #========================Find max number from list
# numbers=[30,50,60,70,20]
# maximum=numbers[0]
# minimum=numbers[0]
# for number in numbers:
#     if number > maximum:
#         maximum=number
#     if number <minimum:
#         minimum=number
# print("Maximum Number",maximum)
#
# print("Minimum Number",minimum)


#
# students=["Aman", "Priya", "Aman", "Rahul", "Priya", "Neha"]
#
# print(len(students))
# unique_students = set(students)
# print("Unique Students",unique_students)
# print("Count of Uniques Students registered",len(unique_students))
# print("priya" in unique_students)
# print(unique_students.add("Rohit"))
# print(unique_students)




#Two Classroom Attendance Analyzer
# Two trainers recorded attendance:
#     python_class = {"Aman", "Rahul", "Priya", "Neha", "Karan"}
#     playwright_class = {"Rahul", "Priya", "Rohit", "Karan"}
#
# Complete these tasks:
# # a. Print all students who attended at least one class.
# python_class = {"Aman", "Rahul", "Priya", "Neha", "Karan"}
# playwright_class = {"Rahul", "Priya", "Rohit", "Karan"}
# print(python_class)
# print(playwright_class)
# b. Print students who attended both classes.
# for python in python_class:
#     print(python)
# for playwright in playwright_class:
#     print(playwright)
#         if python == playwright:
#             print(python)
# # c. Print students who attended Python only.
# # d. Print students who attended Playwright only.
# # e. Print the total number of unique students across both classes.
#
# #====================================11/30/2026================================
# # A dictionary is something which stores information in key-value pairs
# student = {
#     "name": "Rahul",
#     "age": 25,
#     "marks": 85
# }
# # add a new key value pair
# student["city"] = "New York"
# student["age"] = 40
#
# print(student)
# print(student.get("name"))
# print(student["name"])
#
# #the output using get will be None if key is not existing, so its safer method to use
# print(student.get("email", "Not available"))
#
# # python gives an error if key doesn't exist
# # print(student["email"])
#
# # print(student[0]) ---------> we cannot access using index, we normally access data using the key
# student2 = ["RAHUL", 25,85]
# if 25 in student2:
#     print("25 is present")
# print(student2)
#
# #Check whether a key Exists
# if "email" in student:
#     print("Email is available")
#     print(student.get("email"))
#     print(student["email"])
# else:
#     print("Email is not available")
#
# # print all keys
# print(student.keys())
#
# # print all values
# print(student.values())
#
# # print both
# print(student.items())
#
# # check if student city is new york or not
# list = student.values()
# print(list)
#
# for i in student.values():
#     if i == "New York":
#         print("yes new york is available")
#
#
# # Remove a key
# student.pop("name")
# print(student)
#
# # Remove all entry
# student.clear()
# print(student)
#


student={
    "name": "Priya",
    "marks": 76,
    "city": "Hyderabad"
}
#Print student name
print(student.get("name"))
# change marks from 76 to 82
student["marks"]=82
print(student.get("marks"))
student["result"]="PASS"
print(student.get("result"))
# check whether "city" exists or not
if "city" in student:
    print(student.get("city"),"," "city is available")
else:
    print("city is not available",student.values("city"))
# print every key-value pair
print(student.items())
for key,value in student.items():
    print(key,"=",value)
