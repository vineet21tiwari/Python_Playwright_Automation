class Employee:
    def __init__(self, name, id,salary):
        self.name = name
        self.id = id
        self.salary = salary
    def display_details(self): # Instance Method
        print("Name:", self.name)
        print("ID:", self.id)
        print("Salary:", self.salary)

emp_1 = Employee("Tom", 10001,10000)
emp_2= Employee("Jim", 10002,20000)

emp_1.display_details()
emp_2.display_details()
