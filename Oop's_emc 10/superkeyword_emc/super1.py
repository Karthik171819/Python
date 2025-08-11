class a:
    def __init__(self):
        print("im the parent class i print when the super call me ")
    def display(self):
        print("im A class")

class b():
    def __init__(self):
        super().__init__()
        print(" im B class")

class c(b,a):
    def __init__(self):
        super().__init__()
        print(" im c class")

obj=c()
