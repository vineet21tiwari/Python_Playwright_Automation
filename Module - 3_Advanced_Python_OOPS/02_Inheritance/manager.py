from employee import Employee

class Manager(Employee):
    def __init__(self,name,salary,department,employee_id):
        super().__init__(name,salary)
        self.department = department
        self.employee_id = employee_id
    def handle_department(self):
        print(self.name,"is handling:", self.department,"and works with",self.employee_id)

    def work(self):
        print("Manager is working")


manager_1 = Manager("Robert",50000,"IT",1001)
manager_2 = Manager("Charlie",60000,"HR",1002)
manager_3 = Manager("Kate",65000,"Legal",1003)

manager_1.display_details()
manager_1.handle_department()
manager_2.display_details()
manager_2.handle_department()
manager_3.display_details()
manager_3.handle_department()

manager_3.work()