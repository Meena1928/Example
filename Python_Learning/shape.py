
import math

# Parent class
class Shape:

    def area(self):
        pass


# Child class 1
class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


# Child class 2
class Rectangle(Shape):

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Child class 3
class Square(Shape):

    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side


# Creating objects
c = Circle(5)
r = Rectangle(10, 5)
s = Square(4)

print("Circle area:", c.area())
print("Rectangle area:", r.area())
print("Square area:", s.area())
