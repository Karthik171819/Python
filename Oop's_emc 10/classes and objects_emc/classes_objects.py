class goa:
    def __init__(self,name):
        self.name=name
    def party(self):
        print(f"{self.name} lets start party")
    def beach(self):
        print("enjoy in beach")

ramesh=goa("Ramesh")
ramesh.name="Ramesh ramsamy"
print(ramesh.name)
ramesh.party()
ramesh.beach()
