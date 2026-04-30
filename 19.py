# Program: Read entire file

file = open("data.txt", "r")
content = file.read()
print(content)
file.close()