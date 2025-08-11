class Animal:
    def sound(self):
        print("animal roars")

#derived class of animal
class Dog(Animal):
    def sound(self):
        print("dog barks")

#another derived class from animal this also inherit from animal
class Bird(Animal):
    def sound(self):
        print("birds sing")

dog=Dog()
dog.sound()

bird=Bird()
bird.sound()

animal=Animal()
animal.sound()
