import pandas as pd

data = {
    "Name": ["Pratap", "Rahul", "Amit"],
    "Age": [30, 25, 28],
    "Salary": [50000, 40000, 45000]
}

df = pd.DataFrame(data)

print(df)