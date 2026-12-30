# Practical 10: Artificial Neural Network with backpropagation
from sklearn.neural_network import MLPClassifier

# XOR dataset
X = [[0, 0], [0, 1], [1, 0], [1, 1]]
y = [0, 1, 1, 0]

# MLPClassifier trains a neural network using backpropagation
model = MLPClassifier(
    hidden_layer_sizes=(4,),
    activation="tanh",
    solver="lbfgs",
    max_iter=5000,
    random_state=1
)

model.fit(X, y)
predictions = model.predict(X)

print("Actual output:   ", y)
print("Predicted output:", predictions.tolist())
