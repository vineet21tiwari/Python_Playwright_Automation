from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    salary: float
    department: str = "QA"
    is_active: bool = True

employee1 = Employee("Bob",50000,"QA")
employee2 = Employee("Bob",50000,"QA")
employee3 = Employee("Alice",40000,"DEV")

print(employee1.name)
employee1.name = "Bob2"

print(employee1==employee2)
print(employee1)

# 0x000001F179E970E0
# 0x000001A5039670E0