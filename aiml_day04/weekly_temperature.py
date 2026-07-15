import matplotlib.pyplot as plt

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperatures = [30, 32, 31, 33, 35, 34, 32]

plt.plot(days, temperatures, marker="o", color="blue", label="Temperature")

plt.title("Daily Temperatures for a Week")
plt.xlabel("Days")
plt.ylabel("Temperature (°C)")
plt.legend()
plt.grid(True)

plt.savefig("weekly_temperature.png")
# plt.show()   # Local machine par use karein