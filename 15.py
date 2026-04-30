# Program: Car class without constructor

class Car:
    def set_details(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car: {self.year} {self.brand} {self.model}")

car1 = Car()
car1.set_details("Tesla", "Model S", 2023)
car1.display_info()