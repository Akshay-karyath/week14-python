class Employee:
    company = "Infython"
    def __init__(self, name):
        self.name = name 
    def display(self):
        print(f"Employee Name: {self.name}, Company: {Employee.company}")
emp1 = Employee("Akshay")
emp2 = Employee("Albin")
emp1.display()
emp2.display()