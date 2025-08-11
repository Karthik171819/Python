#protected here what it says mean it can able to accesss the variable in derived or child class 
class company:
    def __init__(self):
        self._name="GOOGLE HI" #single underscore refers that the class is protected

class child(company):
    def childclass(self):
        pass

obj=child()
print(obj._name)
    
