# Practical 5: Simple and Multiple Linear Regression
import numpy as np
from sklearn.linear_model import LinearRegression

# PART A: Simple Linear Regression (one input feature)
# Study hours -> Marks
X_simple = np.array([[1], [2], [3], [4], [5], [6]])
y_simple = np.array([20, 35, 50, 65, 80, 95])

simple_model = LinearRegression()
simple_model.fit(X_simple, y_simple)
simple_prediction = simple_model.predict([[7]])

print("SIMPLE LINEAR REGRESSION")
print("Slope:", simple_model.coef_[0])
print("Intercept:", simple_model.intercept_)
print("Predicted marks for 7 study hours:", simple_prediction[0])

# PART B: Multiple Linear Regression (two input features)
# Study hours and attendance -> Marks
X_multiple = np.array([
    [1, 60], [2, 65], [3, 70], [4, 75],
    [5, 80], [6, 85], [7, 90], [8, 95]
])
y_multiple = np.array([35, 40, 45, 50, 55, 60, 65, 70])

multiple_model = LinearRegression()
multiple_model.fit(X_multiple, y_multiple)
multiple_prediction = multiple_model.predict([[6, 88]])

print("\nMULTIPLE LINEAR REGRESSION")
print("Coefficients:", multiple_model.coef_)
print("Intercept:", multiple_model.intercept_)
print("Predicted marks for 6 hours and 88% attendance:",
      multiple_prediction[0])
