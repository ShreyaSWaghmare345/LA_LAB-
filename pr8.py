# Practical 8: Naive Bayes classification
from sklearn.naive_bayes import GaussianNB

# Input: study hours; Output: 0 = Fail, 1 = Pass
X = [[1], [2], [2.5], [3], [4], [5], [6], [7]]
y = [0, 0, 0, 0, 1, 1, 1, 1]

model = GaussianNB()
model.fit(X, y)

new_student = [[5]]
prediction = model.predict(new_student)

print("Predicted class:", prediction[0])
print("Result:", "Pass" if prediction[0] == 1 else "Fail")
