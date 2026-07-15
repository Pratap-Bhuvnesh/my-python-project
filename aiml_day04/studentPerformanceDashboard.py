import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Amit", "Rahul", "Priya", "Neha", "Riya"],
    "Marks": [78, 92, 85, 67, 88]
}

df = pd.DataFrame(data)

plt.bar(df["Name"], df["Marks"])

plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.savefig("studentperformance.png")