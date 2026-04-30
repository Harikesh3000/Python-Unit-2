# Program: Read specific sheet from Excel

import pandas as pd

df = pd.read_excel("multi_sheet.xlsx", sheet_name="People")
print(df)