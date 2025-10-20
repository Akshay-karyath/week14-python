class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def display(self):
        print(f"Student Name: {self.name}, Marks: {self.marks}")
student1 = Student("Akshay", 85)
student1.display()