class Employee:
    company_name = "ABC Technologies"

    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("company_name:",self.company_name)

    def work(self):
        print("Employee is working")

employee1 = Employee("employee1",10000)
employee2 = Employee("employee2",20000)
employee1.display_details()
