# Program: Write multiple sheets

import pandas as pd

data1 = pd.DataFrame({
    "Name": ["Alice", "Bob"],
    "Age": [25, 30]
})

data2 = pd.DataFrame({
    "City": ["Paris", "London"],
    "Country": ["France", "UK"]
})

with pd.ExcelWriter("multi_sheet.xlsx") as writer:
    data1.to_excel(writer, sheet_name="People", index=False)
    data2.to_excel(writer, sheet_name="Cities", index=False)