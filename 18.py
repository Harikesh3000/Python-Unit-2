# Program: Destructor in Python

class Employee:
    def __init__(self, name):
        self.name = name
        print("Employee created")

    def __del__(self):
        print("Destructor called, Employee deleted")

emp = Employee("John")
del emp