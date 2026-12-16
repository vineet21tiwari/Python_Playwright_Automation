class Student:
    school_name = "ABC School"
    def __init__(self,name=None,marks=None,city=None,course=None):
        self.name = name
        self.marks = marks
        self.city = city
        self.course = course

    def display_details(self):
        print("Name: ", self.name)
        print("Marks: ", self.marks)
        print("City: ", self.city)
        print("Course: ", self.course)

    def check_results(self):
        if self.marks >= 40:
            return "Pass"
        return "Fail"






# student1 = Student("John",86,"New York","Python")
# student3 = Student("Jonathan",45)
# # student1.name = "John"
# # student1.marks = 85
#
# student2 = Student()
# print(student2.name,student2.marks,student2.city,student2.course)
# student2.name = "Mike"
# student2.city = "New York"
# student2.course = "Python"
#
# # print(student1.name , student1.marks ,student1.city, end = " ")
# # print()
# # print(student2.name, student2.city, student2.course, end = " ")
# print(" Name"," marks"," city"," course")
# print(student1.name,student1.marks,student1.city,student1.course)
# print(student2.name,student2.marks,student2.city,student2.course)
# print(student3.name,student3.marks,student3.city,student3.course)
