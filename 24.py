# Program: Read first 100 characters

with open("data.txt", "r") as file:
    content = file.read(100)
    print(content)