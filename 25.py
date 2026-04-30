# Program: Store file lines in list

lines_list = []

with open("data.txt", "r") as file:
    for line in file:
        lines_list.append(line.strip())

print(lines_list)