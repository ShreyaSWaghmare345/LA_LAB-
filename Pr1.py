# Practical 1: Import and export data using Pandas
import pandas as pd

# Create a small student dataset
data = {
    "Name": ["Asha", "Rahul", "Neha", "Amit"],
    "Age": [20, 21, 19, 22],
    "Marks": [85, 78, 92, 74]
}
df = pd.DataFrame(data)

# Export data to a CSV file
df.to_csv("students.csv", index=False)
print("Data exported to students.csv")

# Import data from the CSV file
new_df = pd.read_csv("students.csv")
print("\nImported data:")
print(new_df)
