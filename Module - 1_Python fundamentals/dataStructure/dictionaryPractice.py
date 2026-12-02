# #
# student = {
#     "name": "Priya",
#     "marks": 76,
#     "city": "Hyderabad"
# }
#
# # print the student's name
# # change marks from 76 to 82
# # Add "result" : "Pass"
# # check whether "city" exists or not
# # print every key-value pair
#
# #Print student name
# print(student.get("name"))
# # change marks from 76 to 82
# student["marks"]=82
# print(student.get("marks"))
# student["result"]="PASS"
# print(student.get("result"))
# # check whether "city" exists or not
# if "city" in student:
#     print(student.get("city"))
# else:
#     print("city is not available")
# # print every key-value pair
# print(student.items())
# print(student)
#
# for key,value in student.items():
#     print(key, " = ", value)
# student2 = [10,20,30,40]
# for i in student2:
# #     print(i)
# students = [
#     {"name": "Aman", "marks": 78},
#     {"name": "Rahul", "marks": 35},
#     {"name": "Priya", "marks": 92},
#     {"name": "Neha", "marks": 67}
# ]
# # Print every student's name and marks.
# # Print Pass if marks are >= 40, otherwise Fail.
# # Count total passed and failed students.
# # Find the student with the highest marks.
# # Calculate the class average.
#
# pass_count = 0
# fail_count = 0
# total_marks = 0
# highest_student = students[0]
#
# for student in students:
#     print("Name:", student["name"], end = " ")
#     print("Marks:", student["marks"])
#
#     if student["marks"] >=40 :
#         pass_count += 1
#     else:
#         fail_count += 1
#
#     total_marks += student["marks"]
#
#     if student["marks"] > highest_student["marks"]:
#         highest_student = student
#
# print("Pass count:", pass_count)
# print("Fail count:", fail_count)
# print("Topper ", highest_student["name"])
# print("Highest marks : ", highest_student["marks"])
# print("class Average : ", total_marks/len(students))

orders = [
    {"id": 101, "amount": 1200, "status": "Delivered"},
    {"id": 102, "amount": 2500, "status": "Pending"},
    {"id": 103, "amount": 1800, "status": "Delivered"},
    {"id": 104, "amount": 900, "status": "Cancelled"},
    {"id": 105, "amount": 3200, "status": "Delivered"}
]

# Prints each order's id, amount, and status.
# Counts how many orders are:- Delivered Pending Cancelled
# Calculates the total amount of delivered orders only.
# Finds the order with the highest amount manually using a loop.
# Calculates the average amount of all orders.
# Prints all orders whose amount is greater than the average.

































