import numpy as np
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
product_a = [120, 150, 170, 200]
product_b = [100, 130, 160, 190]

plt.plot(months, product_a, label="Product A")
plt.plot(months, product_b, label="Product B")

plt.legend()

plt.title("Sales Comparison")

plt.savefig("multiplelines.png")