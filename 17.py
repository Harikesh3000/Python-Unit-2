# Program: Student class

class Student:
    def __init__(self, name, roll_no, grade):
        self.name = name
        self.roll_no = roll_no
        self.grade = grade

    def display_info(self):
        print(f"Student Name: {self.name}, Roll No: {self.roll_no}, Grade: {self.grade}")

student1 = Student("Alice", 101, "A")
student2 = Student("Bob", 102, "B")

student1.display_info()
student2.display_info()