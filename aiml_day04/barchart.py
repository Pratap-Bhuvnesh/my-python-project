import matplotlib.pyplot as plt

subjects = ["Math", "Science", "English"]
marks = [85, 92, 78]

plt.bar(subjects, marks)

plt.title("Student Marks")
plt.xlabel("Subject")
plt.ylabel("Marks")

plt.savefig("barchart.png")