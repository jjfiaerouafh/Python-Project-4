#SHAPE DRAWING APPLICATION
from abc import ABC, abstractmethod
import math
# Abstract Class
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def draw(self):
        pass
# Subclass 1 - Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * self.radius * self.radius
    def draw(self):
        print("Drawing a Circle")
# Subclass 2 - Rectangle
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def draw(self):
        print("Drawing a Rectangle")
# Subclass 3 - Triangle
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5 * self.base * self.height
    def draw(self):
        print("Drawing a Triangle")
# Creating Objects
circle = Circle(7)
rectangle = Rectangle(10, 5)
triangle = Triangle(6, 4)
# Displaying Results
circle.draw()
print("Circle Area:", circle.area())
print()
rectangle.draw()
print("Rectangle Area:", rectangle.area())
print()
triangle.draw()
print("Triangle Area:", triangle.area())