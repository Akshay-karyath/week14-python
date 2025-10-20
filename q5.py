class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width
    def area(self):
        return self.length * self.width
    def compare_area(self, other):
        if self.area() > other.area():
            print("First rectangle is larger.")
        elif self.area() < other.area():
            print("Second rectangle is larger.")
        else:
            print("Both rectangles have the same area.")
rect1 = Rectangle(25, 5)
rect2 = Rectangle(30, 6)
rect1.compare_area(rect2)