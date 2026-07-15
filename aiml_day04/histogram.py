import numpy as np
import matplotlib.pyplot as plt

marks = np.random.randint(40, 100, 100)
print(marks)
plt.hist(marks, bins=10)

plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")

plt.savefig("histogram.png")