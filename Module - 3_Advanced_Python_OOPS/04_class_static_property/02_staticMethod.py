class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    @staticmethod
    def is_valid_marks(marks):
        if marks >=0 and marks <=100:
            return True
        else:
            return False

student1 = Student("John",100)
print(Student.is_valid_marks(85))
print(Student.is_valid_marks(150))