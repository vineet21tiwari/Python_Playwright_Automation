#Q:1.1
# Take the student's name, age, class name, Maths marks, Science marks and English marks from the
# # user.
# # Convert age to an integer. Choose a suitable numeric type for marks.
# # Calculate total marks out of 300.
# # Calculate the average marks.
# # Calculate the student's age after 5 years.
# # Print a clean student summary containing all original and calculated values.
# # Use
# # type() to display the data types of name, age and average
#
# Student_name = input('Enter the Student name: ')
# age = (int(input('Enter your age: ')))
# class_name = input('Enter your class name: ')
# Maths_marks = float(input('Enter your maths marks: '))
# Science_marks = float(input('Enter your science marks: '))
# English_marks = float(input('Enter your english marks: '))
# Total_marks = Maths_marks + Science_marks + English_marks
# if Total_marks > 300:
#     print("totalmarks can not exceed 300. Please enter valid marks")
# else :
#     average_marks = Total_marks / 3
# age_after_5_years = age + 5
#
# print("Student Summary: ")
# print("Student Name:", Student_name)
# print("Age:", age)
# print("Age after 5 years:", age_after_5_years)
# print("Average Marks:", average_marks)
# print("class name:", class_name)
# print("Maths marks:", Maths_marks)
# print("Science marks:", Science_marks)
# print("English marks:", English_marks)
# print("Total marks:", Total_marks)
# print("Data Types: ")
#
# print("Name type:", type(Student_name))
# print("Age type:", type(age))
# print("average marks type:", type(average_marks))

#Q1.2
# Ask for customer name, product name, product price and quantity.
# Store product price as
# float and quantity as
# int .
# Calculate the subtotal: price x quantity.
# Ask the user to enter a delivery charge and add it to the subtotal.
# Ask for an advance amount already paid and subtract it from the bill.
# Print subtotal, delivery charge, final bill and remaining amount to pay.
# Display the data types of product name, price, quantity and final bill.

# input("Enter customer name: ")
# product_name = input("Enter product Name: ")
# product_price = float(input("Enter product price: "))
# quantity = int(input("Enter quantity: "))
# subtotal_price = product_price * quantity
# delivery_charge = float(input("Enter delivery charge: "))
# final_price = subtotal_price + delivery_charge
# advance_amount = float(input("Enter advance amount already paid: "))
# remaining_amount = final_price - advance_amount
# print("subtotal:", subtotal_price)
# print("delivery charge:", delivery_charge)
# print("final price:", final_price)
# print("remaining amount to pay:", remaining_amount)
# print("Data type of product name: ", type(product_name))
# print("Data type of product price: ", type(product_price))
# print("Data type of quantity: ", type(quantity))
# print("Data type of subtotal: ", type(subtotal_price))

#1.3
# Take customer name, restaurant name, item name, price per item and quantity.
# Ask separately for packaging charge and delivery charge.
# Convert price and charges to
# float , and quantity to
# Calculate food cost: price per item x quantity.
# Calculate the complete payable amount by adding packaging and delivery.
# Ask how many people are sharing the order and calculate cost per person.
# Print an order summary and the data types of quantity and payable amount.
# input("Enter customer name: ")
# input("restaurant name: ")
# item_name = input("item name: ")
# price_per_item = float(input("price per item: "))
# quantity = int(input("quantity: "))
# package_charge = float(input("package charge: "))
# delivery_charge = float(input("delivery charge: "))
# food_cost = price_per_item * quantity
# payable_amount = food_cost + package_charge + delivery_charge
# people_sharing = int(input("how many people are sharing the order: "))
# cost_per_person = payable_amount / people_sharing
# print("Order summary:")
# print("food cost:", food_cost)
# print("payable amount:", payable_amount)
# print("people sharing cost:", cost_per_person)
# print("cost per person:", cost_per_person)
# print("quantity data type:", type(quantity))
# print("payable_amount data type:", type(payable_amount))

#@1.4
#Take traveller name, destination, one-way distance in km, vehicle mileage in km/litre and fuel price
# per litre.
# Convert distance, mileage and fuel price to float .
# Calculate round-trip distance.
# Calculate litres of fuel required: round-trip distance / mileage.
# Calculate total estimated fuel cost.
# Ask the number of travellers and calculate fuel cost per traveller.
# Print all results with meaningful labels and verify the type of total fuel cost.
# input("Enter traveller name: ")
# input("Enter travller address: ")
# Traveler = int(input("Enter number of travellers: "))
# one_way_distance = float(input("Enter traveller distance in KM: "))
# mileage = float(input("Enter traveller mileage in km/litre: "))
# Fuel_price = float(input("Enter traveller fuel price per litre: "))
# round_trip_distance = one_way_distance * 2
# litres_of_fuel_required = round_trip_distance / mileage
# total_fuel = litres_of_fuel_required * Fuel_price
# fuel_cost_per_traveller = total_fuel * Traveler
#
# print("number of travellers: ", Traveler)
# print("traveller distance in km: ", one_way_distance)
# print("mileage in km/litre: ", mileage)
# print("fuel price in km/litre: ", fuel_cost_per_traveller)
# print("round_trip_distance:", round_trip_distance)
# print("traveller mileage: ", mileage)
# print("litres_of_fuel_required:", litres_of_fuel_required)
# print("Total fuel cost:", fuel_cost_per_traveller)
# print("total_fuel:", total_fuel)

# Take employee name, company name and monthly salary.
# Ask for monthly transport allowance and monthly food allowance.
# Calculate total monthly income including both allowances.
# Calculate total yearly income by multiplying monthly income by 12.
# Ask for monthly personal expenses and calculate yearly personal expenses.
# Calculate yearly amount left after personal expenses.
# Print the salary snapshot and show types of monthly salary and yearly amount left.
# employee_name = input("Enter employee name: ")
# company_name = input("Enter company name: ")
# monthly_salary =float(input("Enter monthly salary: "))
# monthly_transport_allowance = float(input("Enter monthly transport_allowance: "))
# monthly_food_allowance = float(input("Enter monthly food_allowance: "))
# Total_monthly_income = monthly_salary + monthly_transport_allowance +monthly_food_allowance
# total_yearly_income = Total_monthly_income * 12
# monthly_personal_expense =float(input("Enter monthly_personal_expense: "))
# yearly_personal_expense = monthly_personal_expense * 12
# yearly_amount_left = total_yearly_income - yearly_personal_expense
# print("employee Name: ", employee_name)
# print("Company Name: ", company_name)
# print("Monthly Salary: ", monthly_salary)
# print("yearly_amount_left: ", yearly_amount_left)
# print("Monthly Salary: ", type(Total_monthly_income))
# print("yearly_amount_left: ", type(yearly_amount_left))


# # print the student's name
# # change marks from 76 to 82
# # Add "result" : "Pass"
# # check whether "city" exists or not
# # print every key-value pair
# student = {
#     "name": "Priya",
#     "marks": 76,
#     "city": "Hyderabad"
# }
# print(student["name"])
# student["marks"] = 82
# print(student)
# student["results"] = "pass"
# print(student)
# if "city" in student:
#     print(student.get("city"))
# else:
#     print("city not found")
# print(student.items())
# print(student.keys())
# print(student.values())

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

for order in orders:
    print("order", order["id"])
    print("amount", order["amount"])
    print("status", order["status"])
delivered_count = 0
pending_count = 0
canceled_count = 0
for order in orders:
 if order["status"] == "Delivered":
     delivered_count += 1
     elif order["status"] == "Pending":
     pending_count += 1
     else: order["status"] = "Cancelled"
     canceled_count += 1

     print("delivered", delivered_count)
     print("pending", pending_count)
     print("canceled", canceled_count)


total_delivery_amount = delivered_count + pending_count + canceled_count
print("total delivery amount", total_delivery_amount)

higest_order = orders[0]
for order in orders:
    if order["amount"] > higest_order["amount"]:
        higest_order = order
        print("higest order", higest_order["id"])
        print("higest order", higest_order["amount"])
    average_amount = order["amount"] / total_delivery_amount
    print("average amount", average_amount)
   for order in orders:
     if order["amount"] > average_amount:
         if order["status"] == "Delivered":
             if order["status"] == "Pending":
                 if order["status"] == "Cancelled":
                     order["status"] = "Delivered"




