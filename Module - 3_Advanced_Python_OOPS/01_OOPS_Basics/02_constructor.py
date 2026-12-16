class Student:
    school_name = "ABC SCHOOL"
    def __init__(self, name, marks):
        self.name = name  #instance variables
        self.marks = marks

    # we have data inside the object, we can also put functionality related to that
    # data inside the class , called instance methods
    def display_details(self): # instance method
        print("Name : ", self.name)
        print("Marks : ", self.marks)
        print("school : ", self.school_name)

student1 = Student("John",85)
student2 = Student("Michael",90)
# student class
#     school_name = "ABC SCHOOL"
#
# student1
#     name = John
#     marks = 85
#
# student2
#     name = michael
#     marks = 90
student1.display_details()
student2.display_details()

student1.school_name = "school name changed"
# student class
#     school_name = "ABC SCHOOL"
#
# student1
#     name = John
#     marks = 85
#     school_name = "school name changed"
#
# student2
#     name = michael
#     marks = 90

student1.display_details()
student2.display_details()

# RAM -------> MEMORY --->
# slot 1 : school_name ----> every object is going to access same memory location -> class variable
# student1 ---------> own memory -----> name and marks
# student2 ---------> own memory -----> name and marks