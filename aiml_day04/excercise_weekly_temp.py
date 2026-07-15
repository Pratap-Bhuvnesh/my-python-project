import matplotlib.pyplot as plt
import pandas as pd

data = {
    "Day": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "Temperature": [22, 24, 19, 23, 25]
}
df = pd.DataFrame(data)

plt.plot(df["Day"], df["Temperature"], marker='o')
plt.title("Weekly Temperature")
plt.xlabel("Day")
plt.ylabel("Temperature (°C)")
plt.savefig("excercise_weekly_temp.png")
print(df)
