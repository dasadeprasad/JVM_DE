#1. Create a class representing a Circle

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius


c = Circle(5)

print("Area:", c.area())
print("Circumference:", c.circumference())

Output:

Area: 78.5
Circumference: 31.400000000000002