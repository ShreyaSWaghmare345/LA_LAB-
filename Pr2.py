# Practical 2: Data preprocessing techniques
import pandas as pd
from sklearn.preprocessing import LabelEncoder, MinMaxScaler

data = {
    "Name": ["Asha", "Rahul", "Neha", "Amit", "Asha"],
    "Age": [20, 21, None, 22, 20],
    "Marks": [85, 78, 92, 74, 85],
    "Gender": ["Female", "Male", "Female", "Male", "Female"]
}
df = pd.DataFrame(data)

print("Original data:")
print(df)

# Fill missing Age values with the column mean
df["Age"] = df["Age"].fillna(df["Age"].mean())

# Remove duplicate rows
df = df.drop_duplicates()

# Convert text labels into numbers
encoder = LabelEncoder()
df["Gender"] = encoder.fit_transform(df["Gender"])

# Scale Age and Marks between 0 and 1
scaler = MinMaxScaler()
df[["Age", "Marks"]] = scaler.fit_transform(df[["Age", "Marks"]])

print("\nPreprocessed data:")
print(df)
