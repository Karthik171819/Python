class calculator:
    def __init__(self, a, b):
        self.a=a
        self.b=b
    def add(self):
        print("add",self.a+self.b)
    def sub(self):
        print("sub",self.a-self.b)
Add=calculator( 2,3)
Add.add()

Sub=calculator(2,3)
Sub.sub()
    
