class Student:
    school_name = "ABC School"

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    #class method
    @classmethod
    def change_school(cls,new_school):
        cls.school_name = new_school

    # Instance method
    def display_details(self):
        print("Name: ", self.name)
        print("Marks: ", self.marks)

    # static method
    @staticmethod
    def is_valid_marks(marks):
        if marks >= 0 and marks <= 100:
            return True
        else:
            return False

# self -------> current object
# cls --------> current class

student1 = Student("Alex",100)
student2 = Student("Bob",200)

student1.change_school("XYZ School")

print(student1.school_name)
print(student2.school_name)
print(Student.school_name)

# Student class
#     school_name = "ABC School"
#
# student1
#     name = "Alex"
#     school_name = "XYZ School"
#
# student2
#     name = "Bob"