import pandas as pd

df = pd.read_csv("employees.csv")

print(df)
print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
print("Filter Data")
#Employees with salary above 45000:
df_filtered = df[df["Salary"] > 45000]
print(df_filtered)
print("Select specific columns")
print(df[["Name","Salary"]])
print(df.info())
print("Sort Data")
print(df.sort_values("Salary"))
print(df.sort_values("Salary", ascending=False))
print("Add New Column")
df["Bonus"] = df["Salary"] * 0.10
print(df)
print("Missing Values")
print(df.isnull().sum())
df.fillna(54, inplace=True)
print(df)
df.dropna(inplace=True)
print(df)
print("Basic Statistics")
print(df.describe())
print("Group By")
data = {
    "Department": ["IT","HR","IT","Sales","HR"],
    "Salary": [50000,30000,60000,40000,35000]
}
df2 = pd.DataFrame(data)
print(
    df2.groupby("Department")["Salary"].mean()
)