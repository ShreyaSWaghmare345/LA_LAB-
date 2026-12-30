
# Practical 12: K-Means Clustering

import matplotlib.pyplot as plt
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

# Generate dataset
X, y = make_blobs(
    n_samples=100,
    centers=3,
    random_state=42
)

# Create K-Means model
model = KMeans(n_clusters=3, random_state=42, n_init=10)

# Train model
model.fit(X)

# Get cluster labels
labels = model.labels_

# Display cluster centers
print("Cluster Centers:")
print(model.cluster_centers_)

print("Cluster Labels:")
print(labels)

# Visualize clusters
plt.scatter(X[:, 0], X[:, 1], c=labels, cmap='viridis')
plt.scatter(
    model.cluster_centers_[:, 0],
    model.cluster_centers_[:, 1],
    color='red',
    marker='X',
    s=200,
    label='Centroids'
)

plt.title("K-Means Clustering")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.legend()
plt.show()
