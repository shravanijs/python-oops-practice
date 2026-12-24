class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        print("Area of square:", self.side * self.side)


class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        print("Area of rectangle:", self.length * self.width)


side = int(input("Enter side of square: "))
length = int(input("Enter length of rectangle: "))
width = int(input("Enter width of rectangle: "))

shapes = [Square(side), Rectangle(length, width)]

for shape in shapes:
    shape.area()