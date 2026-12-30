# Practical 7: Decision Tree classification and new sample prediction
from sklearn.tree import DecisionTreeClassifier, plot_tree
import matplotlib.pyplot as plt

# Input features: study hours and attendance
X = [
    [1, 50], [2, 55], [2, 60], [3, 65],
    [4, 70], [5, 75], [6, 80], [7, 90]
]
# 0 = Fail, 1 = Pass
y = [0, 0, 0, 0, 1, 1, 1, 1]

model = DecisionTreeClassifier(criterion="entropy", random_state=42)
model.fit(X, y)

new_sample = [[5, 78]]
prediction = model.predict(new_sample)

print("New sample [study hours, attendance]:", new_sample[0])
print("Predicted class:", prediction[0])
print("Result:", "Pass" if prediction[0] == 1 else "Fail")

plt.figure(figsize=(9, 5))
plot_tree(model, feature_names=["Study hours", "Attendance"],
          class_names=["Fail", "Pass"], filled=True)
plt.title("Decision Tree")
plt.tight_layout()
plt.show()
