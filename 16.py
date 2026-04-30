# Program: Car class with constructor

class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car: {self.year} {self.brand} {self.model}")

car2 = Car("Tesla", "Model S", 2023)
car2.display_info()