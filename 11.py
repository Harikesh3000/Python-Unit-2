# Program: Variable keyword arguments

def show_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

show_details(name="Alice", age=25, city="Paris")