class laptop:
    def __init__(self, ram, processor):
        self.ram=ram
        self.processor=processor
    def display(self):
        print(f"RAM:{self.ram},\nProcessor:{self.processor}")
hp=laptop("8GB","intel i5")
hp.display()

dell=laptop("16GB","RYZEN")
dell.display()
