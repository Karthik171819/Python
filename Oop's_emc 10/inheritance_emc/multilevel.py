#muti-level inheritance
class grandpa:
    def property(self):
        print("main class this property belongs to my son means dad of ram")

class Dad(grandpa):
    def land(self):
        print("sub class, grandpa gave me land i pass to you my son enjoy")

class Son(Dad):
    def koduku(self):
        print("anubahvinchu raja")

ramobj=Son()
ramobj.land()
ramobj.koduku()
ramobj.property()

daddy=Dad()
daddy.property()

