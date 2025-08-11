class student:

    def __init__(self, Name, Regno):
        self.name=Name
        self.regno=Regno
    def display(self):
        print(f"{self.name}\n{self.regno}")
s1=student("KARTHIK K",27)
s1.display()

s2=student("MAHESH K",21)
s2.display()
