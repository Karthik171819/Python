class phone:
    chargertype="C-TYPE" #class variable assing globally for all instance variable usually use this class in case of same implementation throughout the process
    def __init__(self, Brand, Price):
        self.brand=Brand
        self.price=Price
        #these blocks are instace variable because of using the self keyword it refers the object (using inside the constructor). this would be used in change of an object
    def display(self):
        print(f"BRAND:{self.brand}\nPRICE:{self.price}\nCHARGER_TYPE:{self.chargertype}")
        
samsung=phone("SAMSUNG J6",10000)
samsung.display()

redmi=phone("REDMI",15000)
redmi.display()
