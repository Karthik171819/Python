#single level inheritance
class Parent:
    def dad(self):
        print("im the parent of Ram")
        
class Child(Parent):
    def ram(self):
        print("im the son of my dad (child Class)")

ramobj=Child()
ramobj.dad()
ramobj.ram()



