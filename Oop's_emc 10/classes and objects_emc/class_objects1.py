class laptop:
    def __init__(self,Name,Price, Processor, Ram):
        self.name=Name
        self.Price=Price
        self.Processor=Processor
        self.Ram=Ram
    def system(self):
        print(f"Name:{self.name},\n Price:{self.Price}, Processor:{self.Processor}, RAM:{self.Ram} system detail ")
hp=laptop("HP",60000,"Ryzen","18GB")
hp.system()
print(hp.Processor)
dell=laptop("DELL",65000,"intel i5","16GB")
lenovo=laptop("LENOVO",50000,"intel i3","8GB")

#actually here im using that contructor as well to improve code efficiency
    
