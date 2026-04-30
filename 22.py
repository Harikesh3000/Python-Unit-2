# Program: Safe file reading

with open("data.txt", "r") as file:
    content = file.read()
    print(content)