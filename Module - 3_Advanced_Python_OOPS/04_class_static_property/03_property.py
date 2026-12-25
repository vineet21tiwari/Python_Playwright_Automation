# employee.get_salary()

# employee.salary

class Employee:
    def __init__(self, name: str, salary: float):
        self.name = name
        self.__salary = salary

    @property
    def salary(self)->float:
        return self.__salary




    # def get_salary(self):
    #     return self.__salary
    @salary.setter
    def salary(self, new_salary):
        if new_salary > 0:
            self.__salary = new_salary
        else:
            print("Salary cannot be negative")

    # def set_salary(self, new_salary):
    #     if new_salary > 0:
    #         self.__salary = new_salary
    #     else:
    #         print("Salary cannot be negative")

employee1 = Employee("John",50000)
# print(employee1.get_salary())
print(employee1.salary)
# employee1.set_salary(15000)
employee1.salary = 15000
# print(employee1.get_salary())
print(employee1.salary)
# employee1.set_salary(-15000)
employee1.salary = -15000
print(employee1.salary)
# print(employee1.get_salary())