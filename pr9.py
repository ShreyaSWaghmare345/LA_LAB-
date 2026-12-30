# Practical 9: K-Nearest Neighbors (KNN) classification
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# Input: study hours and attendance; Output: 0 = Fail, 1 = Pass
X = [
    [1, 50], [2, 55], [2, 60], [3, 65],
    [4, 70], [5, 75], [6, 80], [7, 90]
]
y = [0, 0, 0, 0, 1, 1, 1, 1]

# Scaling is useful for distance-based algorithms such as KNN
model = make_pipeline(
    StandardScaler(),
    KNeighborsClassifier(n_neighbors=3)
)
model.fit(X, y)

new_student = [[5, 78]]
prediction = model.predict(new_student)

print("Predicted class:", prediction[0])
print("Result:", "Pass" if prediction[0] == 1 else "Fail")
