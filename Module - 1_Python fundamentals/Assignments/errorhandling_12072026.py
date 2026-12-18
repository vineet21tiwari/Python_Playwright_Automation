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
    print("Student Name: ", student_name)
    print("Marks: ", marks)
    print("Total marks: ", total_marks)
    print("Percentage: ", Percentage)
except ZeroDivisionError:
    print("Student Name: ", student_name)
    print("Marks: ", marks)
except ValueError:
    print("Error: Please enter valid numbers.")
except IndexError:
    print("Error: Invalid subject number.")

else:
    print("Result processed successfully")

finally:
    print("Program completed")

