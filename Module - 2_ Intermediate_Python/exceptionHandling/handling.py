# # try:
# #     number = int(input("Enter a number: "))
# #     print(number)
# #
# # except ValueError:
# #     print("Please enter a valid number")
#
# number = int(input("Enter a number: "))
# print(number)
#
#
# try:
#     a = int(input("Enter a number: "))
#     b = int(input("Enter a number: "))
#     print(a/b)
# except Exception as Errors:
# #     print("denominator should not be 0")
# #
# # try:
# #     # risky cods
# # except someErrors:
# #     # handle errors
# # else:
# #     # runs only if there is no exception
# # finally:
# #     # runs everytime
#
# try:
#     name = input("Enter student name: ")
#     marks = int(input("Enter student marks obtained : "))
#     total_marks = int(input("Enter total marks  : "))
#     percentage = marks/total_marks * 100
#
# except ValueError:
#     print("Please enter a valid value")
#
# except ZeroDivisionError:
#     print("total marks cannot be zero")
#
# else:
#     print("Student : ", name)
#     print("Percentage",percentage,"%")
# finally:
#     print("Program completed")
#
# Ask the user for:
#     Product price
#     Quantity
#     Discount percentage
#
#     calculate :
#     Total = price × quantity
#     Discount amount = Total × discount / 100
#     Final amount = Total - discount amount

# product_price=float(input("Enter product price: "))
# quantity=int(input("Enter quantity: "))
# discount_price=int(input("Enter discount price: "))
# try:
#     total_price=product_price*quantity
#     discount_price=total_price *discount_price/100
#     final_amount=total_price-discount_price
# except ZeroDivisionError:
#     print("Entered price cant be zero")
# except ValueError:
#     print("Please enter valid Product price")
# else:
#     print("Total Price: ",total_price)
#     print("Discount Price: ",discount_price)
#     print("Final Price: ",final_amount)

###################################################################################################################################
# A school wants to create a small program to calculate a
# student's percentage and display the subject selected by the student.
#
# The available subjects are:
# subjects = ["Maths", "Science", "English"]
# Your program should:
# 1. Ask the user to enter the student's name.
# 2. Ask for marks obtained.
# 3. Ask for total marks.
# 4. Ask the user to enter a subject number:
#    - 0 → Maths
#    - 1 → Science
#    - 2 → English
# 5. Calculate: Percentage = marks obtained / total marks × 100
# 6. Display the student's name, selected subject, and percentage.
# 7. Use multiple except blocks to handle possible exceptions. ----> IndexError
# 8. Use else to display "Result processed successfully" only when no exception occurs.
# 9. Use finally to display "Program completed" in every situation


subjects = ["Maths", "Science", "English"]


try:
    student_name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    total_marks = float(input("Enter total marks: "))
    subject_number = int(input("Enter subject number (0-Maths, 1-Science, 2-English): "))
    selected_subject = subjects[subject_number]
    Percentage = marks / total_marks * 100

except ZeroDivisionError:
    print("Student Name: ", student_name)
    print("Marks: ", marks)
except ValueError:
    print("Error: Please enter valid numbers.")
else:
    print("Student Name: ", student_name)
    print("Marks: ", marks)
    print("Total marks: ", total_marks)
    print("Percentage: ", Percentage)
finally:
    print("Program completed")




















