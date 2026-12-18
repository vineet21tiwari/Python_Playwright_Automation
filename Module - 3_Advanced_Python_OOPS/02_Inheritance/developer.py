from employee import Employee

class Developer(Employee):
    def __init__(self,name,salary,programming_language):
        super().__init__(name,salary)
        self.programming_language = programming_language

    def write_code(self):
        print(self.name, "  is writing code in ", self.programming_language)

    def work(self):
        super().work()
        print("Developer is working")



developer1 = Developer("John",80000,"Java")
developer2 = Developer("Rick",34000,"Python")

developer1.display_details()
developer1.write_code()
developer2.display_details()
developer2.write_code()
developer2.work()