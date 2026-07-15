import matplotlib.pyplot as plt

labels = ["Python", "Java", "JavaScript"]
students = [40, 25, 35]

plt.pie(students, labels=labels, autopct="%1.1f%%")

plt.title("Programming Language Preference")

plt.savefig("piechart.png")