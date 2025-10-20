class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color
    def show_details(self):
        print(f"Brand: {self.brand}, Color: {self.color}")
car1 = Car("Swift", "White")
car1.show_details()