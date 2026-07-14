import pandas as pd

df = pd.read_csv("student.csv")
print(df)
print("Sort data by marks.")
print(df.sort_values("Marks", ascending=False))
print("Count students per grade.")
print(df.groupby("Grade")["Name"].count())
print("Count students per grade.")
print(df.groupby("Grade")["Name"].count())