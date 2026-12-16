from employee import Employee

class Developer(Employee):

    def write_code(self):
        print(self.name, "  is writing code")



developer1 = Developer("John",80000)
developer2 = Developer("Rick",34000)

developer1.display_details()
developer1.write_code()
developer2.display_details()
developer2.write_code()