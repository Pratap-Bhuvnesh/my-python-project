import pandas as pd

student = {
    "name": ["Alice", "Bob", "Charlie", "David", "Eva"],
    "marks": [25, 60, 35, 40,45],
    "department": ["English", "History", "History", "History", "History"],    
}

df = pd.DataFrame(student)
print("Total Students:", len(df))
print(df.groupby("department")["marks"].mean())

print("Highest Marks:")
print(df["marks"].max())
print(df[df["marks"] > 40])
df.to_csv("../dddd.csv", index=False)
