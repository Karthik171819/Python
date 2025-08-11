class teacher:

    def __init__(self, name, regno):
        self.name=name
        self.regno=regno
    def display(self):
        print(f"Name of the Teacher:{self.name}\nRegno:{self.regno}")
        
t1=teacher("VIKRAM V",60)
t1.display()

t2=teacher("ROSHAN A",55)
t2.display()
