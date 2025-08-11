class Parent:
    def dad(self):
        print("im the parent of Ram and husband of sara ")
        
class Mother:
    def mom(self):
        print("im the mother of ram sara ")
        
class Child(Parent,Mother):
    def ram(self):
        print("im the son of my dad (child Class)")

#multiple level of inheritance here im accessing the mother class also
objram=Child()
objram.mom()

#single level inheritance
objram.dad()

#class ram itself
objram.ram()

