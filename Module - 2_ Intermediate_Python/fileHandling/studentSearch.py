# search_name = input("Enter your name: ")
#
# found = False
# with open("student.txt","r") as file:
#
#     for line in file:
#         if line.strip().lower() == search_name.lower():
#             found = True
#             break
#
# if found:
#     print("student found")
# else:
#     print("student not found")

with open(r"C:\Users\admin\Documents\Python-playwright-8AM\Module - 1_Python fundamentals\student.txt","r") as file:
    for line in file:
        name,marks,course = line.strip().split(",")

        if course == "Python":
            print(name," ", marks)