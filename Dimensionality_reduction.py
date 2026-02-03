from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import pandas as pd

# Load CSV
df = pd.read_csv("/Users/samanneupane/Pictures/Python/visabot/per_task_metrics_full_with_status.csv")

# Select numeric columns
numeric_cols = ["disk_io_request","reserved","runtime","cpu_mean","mem_mean","io_mean","cpu_burstiness","io_burstiness","latency"]
X = df[numeric_cols].fillna(0)

# Scale
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# PCA
pca = PCA(n_components=3)
X_pca = pca.fit_transform(X_scaled)

print("Explained variance ratio:", pca.explained_variance_ratio_)
