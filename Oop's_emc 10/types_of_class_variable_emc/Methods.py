class laptop:
    charger="B-TYPE"

    def __init__(self):
        self.brand=""
        self.price=35
        
    def setPrice(self,price):
        self.price=price
        
    def getPrice(self):
        print(self.price)
        
    @classmethod
    def charger(cls):
        cls.charger="C-TYPE"
        print("charger changed from B-TYPE to C-TYPE")

    @staticmethod
    def info():
        print("static method")
        
        

hp=laptop()
hp.setPrice(20000)
hp.getPrice()

laptop.charger()

laptop.info()




        
