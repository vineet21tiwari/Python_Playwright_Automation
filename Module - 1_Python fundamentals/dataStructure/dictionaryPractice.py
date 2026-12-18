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


delivered_status=0
pending_status=0
cancelled_status=0
total_amount=0
delivered_amount= orders[0]
total_delivered_amount=0
highest_amount=orders[0]
average_amount = 0
# Prints each order's id, amount, and status.
for order in orders:
    print("Order Details:",order["id"],order["amount"],order["status"])
# Counts how many orders are:- Delivered Pending Cancelled
    if order["status"]=="Delivered":
        delivered_status+=1
    elif order["status"]=="Pending":
        pending_status+=1
    else:
        cancelled_status+=1
# Calculates the total amount of delivered orders only.
    if order["status"]=="Delivered":
        delivered_amount=order["amount"]
        total_delivered_amount+=delivered_amount

    total_amount+=order["amount"]
    average_amount= total_amount / len(orders)
    if order["amount"] > highest_amount["amount"]:
        highest_amount=order
print("delivered : ",delivered_status)
print("pending : ",pending_status)
print("cancelled : ",cancelled_status)
print("Total Delivered amount:",total_delivered_amount)
# Finds the order with the highest amount manually using a loop
print("Highest amount:",highest_amount["amount"])
# Calculates the average amount of all orders.
print("Average Amount:",average_amount)
# Prints all orders whose amount is greater than the average.
if order["amount"]>average_amount:
    print("Highest Amount:",order["amount"])






























