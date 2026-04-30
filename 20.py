# Program: Read first line of file

file = open("data.txt", "r")
line = file.readline()
print(line)
file.close()