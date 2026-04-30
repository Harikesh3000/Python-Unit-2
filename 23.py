# Program: Search word in file

search_term = "Error"

with open("data.txt", "r") as file:
    for line in file:
        if search_term.lower() in line.lower():
            print("Found:", line.strip())