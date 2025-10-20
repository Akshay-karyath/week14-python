class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print(f"Name: {self.name}")
        print(f"Roll No: {self.roll_no}")
        print(f"Marks: {self.marks}")

    def grade(self):
        if self.marks >= 75:
            print("Grade: A")
        elif self.marks >= 50:
            print("Grade: B")
        else:
            print("Grade: C")

    def update_marks(self, new_marks):
        self.marks = new_marks
        print(f"Marks updated to {self.marks}")

student1 = Student("Akshay", 101, 80)
student2 = Student("Ronaldo", 102, 65)
student3 = Student("Messi", 103, 45)

print("Student 1")
student1.display()
student1.grade()
student1.update_marks(85)
student1.grade()

print("\n Student 2")
student2.display()
student2.grade()

print("\n Student 3")
student3.display()
student3.grade()
student3.update_marks(55)
student3.grade()