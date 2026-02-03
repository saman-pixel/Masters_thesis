import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture
import hdbscan
import matplotlib.pyplot as plt

# ---------------- Input/Output ----------------
INPUT_CSV = "/Users/samanneupane/Pictures/Python/visabot/per_task_metrics_full_with_status.csv"
OUTPUT_CSV = "/Users/samanneupane/Pictures/Python/visabot/per_task_clusters.csv"

# ---------------- Load per-task metrics ----------------
df = pd.read_csv(INPUT_CSV)

# ---------------- Select numeric columns ----------------
numeric_cols = ["disk_io_request","reserved","runtime","cpu_mean","mem_mean",
                "io_mean","cpu_burstiness","io_burstiness","latency"]

X = df[numeric_cols].fillna(0)

# ---------------- Scale ----------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------------- PCA ----------------
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X_scaled)
print("Explained variance ratio (PCA):", pca.explained_variance_ratio_)

# ---------------- Clustering ----------------

# K-Means
kmeans = KMeans(n_clusters=6, random_state=42)
df["cluster_kmeans"] = kmeans.fit_predict(X_pca)

# Gaussian Mixture Model
gmm = GaussianMixture(n_components=6, random_state=42)
df["cluster_gmm"] = gmm.fit_predict(X_pca)

# HDBSCAN
clusterer = hdbscan.HDBSCAN(min_cluster_size=50)
df["cluster_hdbscan"] = clusterer.fit_predict(X_pca)

# ---------------- Map clusters to semantic workload classes ----------------
semantic_mapping = {
    0: "Emergency",
    1: "Real-time",
    2: "Streaming",
    3: "ML Inference",
    4: "Background",
    -1: "Unknown/Other"  # for HDBSCAN noise points
}

df["workload_kmeans"] = df["cluster_kmeans"].map(semantic_mapping)
df["workload_gmm"] = df["cluster_gmm"].map(semantic_mapping)
df["workload_hdbscan"] = df["cluster_hdbscan"].map(semantic_mapping)

# ---------------- Save to CSV ----------------
df.to_csv(OUTPUT_CSV, index=False)
print(f"Saved clustered tasks with workload classes to: {OUTPUT_CSV}")

# ---------------- Optional: quick stats ----------------
print("\nCluster counts (K-Means):\n", df["workload_kmeans"].value_counts())
print("\nCluster counts (GMM):\n", df["workload_gmm"].value_counts())
print("\nCluster counts (HDBSCAN):\n", df["workload_hdbscan"].value_counts())

# ---------------- 2D Scatter Plots ----------------

# K-Means 2D PCA
plt.figure(figsize=(8,6))
plt.scatter(X_pca[:,0], X_pca[:,1], c=df["cluster_kmeans"], cmap='tab10', s=5)
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.title("K-Means Clustering (2D PCA)")
plt.colorbar(label="Cluster ID")
plt.show()

# GMM 2D PCA
plt.figure(figsize=(8,6))
plt.scatter(X_pca[:,0], X_pca[:,1], c=df["cluster_gmm"], cmap='tab10', s=5)
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.title("GMM Clustering (2D PCA)")
plt.colorbar(label="Cluster ID")
plt.show()

# HDBSCAN 2D PCA
plt.figure(figsize=(8,6))
plt.scatter(X_pca[:,0], X_pca[:,1], c=df["cluster_hdbscan"], cmap='tab10', s=5)
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.title("HDBSCAN Clustering (2D PCA)")
plt.colorbar(label="Cluster ID")
plt.show()

# Semantic workload plot (K-Means mapping)
plt.figure(figsize=(8,6))
workload_colors = {"Emergency": "red", "Real-time": "orange", "Streaming": "blue",
                   "ML Inference": "green", "Background": "purple", "Unknown/Other": "gray"}
colors = df["workload_kmeans"].map(workload_colors)
plt.scatter(X_pca[:,0], X_pca[:,1], c=colors, s=5)
plt.xlabel("PCA1")
plt.ylabel("PCA2")
plt.title("K-Means Workload Classes (2D PCA)")
plt.show()
