from employee import Employee

class Manager(Employee):
    def __init__(self,name,salary,department):
        super().__init__(name,salary)
        self.department = department

    def handle_department(self):
        print(self.name,"is handling:", self.department)



manager_1 = Manager("Robert",50000,"IT")
manager_2 = Manager("Charlie",60000,"HR")
manager_3 = Manager("Kate",65000,"Legal")

manager_1.display_details()
manager_1.handle_department()
manager_2.display_details()
manager_2.handle_department()
manager_3.display_details()
manager_3.handle_department()