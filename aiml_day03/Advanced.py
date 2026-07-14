import pandas as pd
def grade(marks):
    if marks >= 90:
        return 'A'
    elif marks >= 80:
        return 'B'
    elif marks >= 70:
        return 'C'
    elif marks >= 60:
        return 'D'
    else:
        return 'F'
data = {
    "Name":["Alice","jajan","Bob","Charlie","David","Eva"],
    "Grade":["A","B","C","A","B","A"],
    "Class":["10th","11th","10th","10th","10th","12th"],
    "Marks":[62,45,34,52,54,64]
}
df = pd.DataFrame(data)
groupbyclass = df.groupby("Class")["Marks"].mean()
print(groupbyclass )

print(df.loc[df.groupby("Class")["Marks"].idxmax()])
df['customGrade'] = df['Marks'].apply(grade)
df.to_csv("finalstudent.csv", index=False)