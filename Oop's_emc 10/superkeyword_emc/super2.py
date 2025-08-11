class animal:
    def display(self):
        print("animal roars")

class dog(animal):
    def display(self):
        super().display()
        print("dog barks")

d=dog()
d.display()
