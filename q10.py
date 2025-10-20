from abc import ABC, abstractmethod 
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass  

class Car(Vehicle):
    def __init__(self, brand, speed):
        self.brand = brand
        self.__speed = speed  

    def start(self):
        print(f"{self.brand} car is starting at speed {self.__speed} km/h.")

    def get_speed(self):
        return self.__speed

    def set_speed(self, new_speed):
        self.__speed = new_speed
        print(f"Speed updated to {self.__speed} km/h.")

my_car = Car("Toyota", 50)
my_car.start()
