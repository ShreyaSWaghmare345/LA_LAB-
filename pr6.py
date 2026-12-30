# Practical 6: Logistic Regression classification
from sklearn.linear_model import LogisticRegression

# Input: study hours; Output: 0 = Fail, 1 = Pass
X = [[1], [2], [2.5], [3], [4], [5], [6], [7]]
y = [0, 0, 0, 0, 1, 1, 1, 1]

model = LogisticRegression()
model.fit(X, y)

new_student = [[4.5]]
prediction = model.predict(new_student)
probability = model.predict_proba(new_student)

print("Predicted class:", prediction[0])
print("Probability [Fail, Pass]:", probability[0])
if prediction[0] == 1:
    print("Result: Pass")
else:
    print("Result: Fail")
