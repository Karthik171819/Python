class Employee:
    def __init__(self, Name, Salary):
        self.name=Name
        self.salary=Salary

class Manager(Employee):
    def __init__(self, Name, Salary, department):
        super().__init__(Name,Salary)
        self.department=department

    def display(self):
        print(f"emp_name: {self.name}\nemp_salary: {self.salary}\nmanager_department: {self.department}")

name = input("Enter employee name: ")
salary = float(input("Enter employee salary: "))
department = input("Enter manager department: ")

obj=Manager(name,salary, department)
obj.display()
