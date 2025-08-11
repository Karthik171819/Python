class Person:
    def __init__(self, name):
        self.name=name

class Student(Person):
    def __init__(self,name, grade):
        super().__init__(name)
        self.grade=grade
        

    def display(self):
        print(f"name : {self.name}\ngrade: {self.grade}")

stu=Student("karthik","A+")
stu.display()

