# Program: Write table to CSV

import csv

data = [
    ["Name", "Age", "City"],
    ["Alice", 25, "Paris"],
    ["Bob", 30, "London"]
]

with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)