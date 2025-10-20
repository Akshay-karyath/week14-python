class Circle:
    def __init__(self, radius):
        self.radius = radius 
    @staticmethod
    def area_of_circle(r):
        area = 3.14 * r * r
        return area
print("Area of circle with radius 8:", Circle.area_of_circle(8))