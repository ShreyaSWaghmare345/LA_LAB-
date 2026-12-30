# Practical 4: Data visualization techniques
import matplotlib.pyplot as plt

students = ["Asha", "Rahul", "Neha", "Amit"]
marks = [85, 78, 92, 74]

# Bar chart
plt.figure()
plt.bar(students, marks)
plt.title("Student Marks - Bar Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# Line chart
plt.figure()
plt.plot(students, marks, marker="o")
plt.title("Student Marks - Line Chart")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()

# Pie chart
plt.figure()
plt.pie(marks, labels=students, autopct="%1.1f%%")
plt.title("Marks Share - Pie Chart")
plt.tight_layout()
plt.show()

# Scatter plot
plt.figure()
plt.scatter([1, 2, 3, 4], marks)
plt.title("Study Hours and Marks - Scatter Plot")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.tight_layout()
plt.show()
