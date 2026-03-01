#EMPLOYEE SALARY SYSTEM
# Base Class
class Employee:
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary
    def calculate_salary(self):
        return self.base_salary
# Subclass 1 - Manager
class Manager(Employee):
    def calculate_salary(self):
        bonus = 0.20 * self.base_salary   # 20% bonus
        return self.base_salary + bonus
# Subclass 2 - Developer
class Developer(Employee):
    def calculate_salary(self):
        bonus = 0.10 * self.base_salary   # 10% bonus
        return self.base_salary + bonus
# Subclass 3 - Intern
class Intern(Employee):
    def calculate_salary(self):
        deduction = 0.05 * self.base_salary   # 5% deduction
        return self.base_salary - deduction
# Creating Objects
emp1 = Manager("Anantha", 50000)
emp2 = Developer("Rahul", 40000)
emp3 = Intern("Sneha", 20000)
# Polymorphism in Action
employees = [emp1, emp2, emp3]
for emp in employees:
    print("Employee Name:", emp.name)
    print("Final Salary:", emp.calculate_salary())
    print()