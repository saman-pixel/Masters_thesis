import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load processed metrics data
df = pd.read_csv('/Users/samanneupane/Pictures/Python/visabot/per_task_clusters.csv')

# Plot 1: Runtime (Latency) Distribution
plt.figure(figsize=(7, 4))
sns.histplot(df['latency'], bins=40, kde=True)
plt.title("Task Latency Distribution")
plt.xlabel("Latency (seconds)")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# Plot 2: CPU vs Memory Utilization, colored by status
plt.figure(figsize=(7, 5))
sns.scatterplot(data=df, x="cpu_mean", y="mem_mean", hue="status", alpha=0.5)
plt.title("CPU vs Memory Utilization by Status")
plt.xlabel("CPU Mean")
plt.ylabel("Memory Mean")
plt.tight_layout()
plt.show()

# Plot 3: CPU Mean by Status (Boxplot)
plt.figure(figsize=(7, 4))
sns.boxplot(x="status", y="cpu_mean", data=df)
plt.title("CPU Mean Utilization by Status")
plt.xlabel("Status")
plt.ylabel("CPU Mean")
plt.tight_layout()
plt.show()

# Plot 4: Burstiness Distributions
fig, axes = plt.subplots(1, 2, figsize=(12, 4))
sns.histplot(df["cpu_burstiness"], bins=30, kde=True, ax=axes[0])
axes[0].set_title("CPU Burstiness Distribution")
axes[0].set_xlabel("CPU Burstiness")
sns.histplot(df["io_burstiness"], bins=30, kde=True, ax=axes[1])
axes[1].set_title("Disk IO Burstiness Distribution")
axes[1].set_xlabel("Disk IO Burstiness")
plt.tight_layout()
plt.show()
def workload_stats(df, col_name):
    """
    Returns a DataFrame with count and percentage of each workload class.
    """
    counts = df[col_name].value_counts(dropna=False).sort_index()
    percentages = (counts / len(df)) * 100

    stats_df = pd.DataFrame({
        "Count": counts,
        "Percentage (%)": percentages.round(2)
    })
    return stats_df

# Compute statistics for each method
print("Columns in DataFrame:", list(df.columns))

stats_kmeans = workload_stats(df, "workload_kmeans").rename_axis("Class")
stats_gmm = workload_stats(df, "workload_gmm").rename_axis("Class")
stats_hdbscan = workload_stats(df, "workload_hdbscan").rename_axis("Class")

# Display distributions separately
print("\n=== Workload Distribution: K-Means ===")
print(stats_kmeans)
print("\n=== Workload Distribution: GMM ===")
print(stats_gmm)
print("\n=== Workload Distribution: HDBSCAN ===")
print(stats_hdbscan)

# Combine results by merging on 'Class' index
combined = stats_kmeans.add_prefix("KMeans_") \
    .merge(stats_gmm.add_prefix("GMM_"), left_index=True, right_index=True, how='outer') \
    .merge(stats_hdbscan.add_prefix("HDBSCAN_"), left_index=True, right_index=True, how='outer')

print("\n=== Combined Comparison Across All Methods ===")
print(combined)
