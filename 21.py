# Program: Read lines into list

file = open("data.txt", "r")
lines = file.readlines()
print(lines)
file.close()