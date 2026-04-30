# Program: Write data to Excel

import pandas as pd

data = {
    "Name": ["Alice", "Bob", "Charlie"],
    "Age": [25, 30, 22],
    "City": ["Paris", "London", "Berlin"]
}

df = pd.DataFrame(data)

df.to_excel("data.xlsx", index=False)