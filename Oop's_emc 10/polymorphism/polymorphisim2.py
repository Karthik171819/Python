class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def area(self):
        l=20
        b=30
        print(l*b)

rectangle=Rectangle()
rectangle.area()

