# Practical 3: Dimensionality reduction using PCA
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

data = {
    "Math": [80, 90, 70, 60, 85, 75],
    "Science": [85, 95, 72, 65, 88, 78],
    "English": [78, 88, 68, 58, 82, 73],
    "Computer": [90, 96, 75, 68, 92, 80]
}
df = pd.DataFrame(data)
print("Original shape:", df.shape)

# Standardize features before applying PCA
scaled_data = StandardScaler().fit_transform(df)

# Reduce four features to two principal components
pca = PCA(n_components=2)
reduced_data = pca.fit_transform(scaled_data)

result = pd.DataFrame(reduced_data, columns=["PC1", "PC2"])
print("\nReduced data:")
print(result.round(3))
print("\nExplained variance ratio:")
print(pca.explained_variance_ratio_.round(3))
