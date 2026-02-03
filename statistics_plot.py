import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import os

# ============================
# File paths
# ============================
RAW_PATH = "/Users/samanneupane/Downloads/alibaba-trace-2017/batch_instance.csv"
CLEAN_PATH = "clean_batch_instance_part_1.csv"
OUTPUT_DIR = "cleaning_analysis_plots"

os.makedirs(OUTPUT_DIR, exist_ok=True)

# ============================
# Load data
# ============================
df_raw = pd.read_csv(RAW_PATH)
df_clean = pd.read_csv(CLEAN_PATH)

# ============================
# Basic counts
# ============================
rows_raw = len(df_raw)
rows_clean = len(df_clean)
rows_dropped = rows_raw - rows_clean

empty_cols_raw = df_raw.isna().all().sum()
empty_cols_clean = df_clean.isna().all().sum()

print("\n===== ROW SUMMARY =====")
print("Rows (Raw):   ", rows_raw)
print("Rows (Clean): ", rows_clean)
print("Rows dropped: ", rows_dropped)

print("\n===== EMPTY COLUMN SUMMARY =====")
print("Empty columns (Raw):   ", empty_cols_raw)
print("Empty columns (Clean): ", empty_cols_clean)

# Save summary text
with open(os.path.join(OUTPUT_DIR, "summary.txt"), "w") as f:
    f.write(f"Rows raw: {rows_raw}\n")
    f.write(f"Rows clean: {rows_clean}\n")
    f.write(f"Rows dropped: {rows_dropped}\n")
    f.write(f"Empty columns raw: {empty_cols_raw}\n")
    f.write(f"Empty columns clean: {empty_cols_clean}\n")

# ============================
# Missing values comparison
# ============================
missing_raw = df_raw.isna().sum()
missing_clean = df_clean.isna().sum()

missing_compare = pd.DataFrame({
    "Missing Before": missing_raw,
    "Missing After": missing_clean
})
missing_compare.to_csv(os.path.join(OUTPUT_DIR, "missing_comparison.csv"))

plt.figure(figsize=(12,6))
missing_compare.plot(kind="bar", figsize=(15,6))
plt.title("Missing Values: Before vs After Cleaning")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "missing_values_plot.png"))
plt.close()

# ============================
# Mean comparison
# ============================
num_raw = df_raw.select_dtypes(include=np.number)
num_clean = df_clean.select_dtypes(include=np.number)

mean_raw = num_raw.mean()
mean_clean = num_clean.mean()

mean_compare = pd.DataFrame({
    "Mean Before": mean_raw,
    "Mean After": mean_clean
})
mean_compare.to_csv(os.path.join(OUTPUT_DIR, "mean_comparison.csv"))

mean_compare.plot(kind="bar", figsize=(15,6))
plt.title("Mean Value Comparison: Before vs After Cleaning")
plt.ylabel("Mean")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "mean_comparison_plot.png"))
plt.close()

# ============================
# Distribution comparison
# ============================
for col in num_raw.columns:
    plt.figure(figsize=(10,5))
    sns.kdeplot(num_raw[col].dropna(), label="Before", fill=True)
    if col in num_clean.columns:
        sns.kdeplot(num_clean[col].dropna(), label="After", fill=True)
    plt.title(f"Distribution Comparison for {col}")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, f"distribution_{col}.png"))
    plt.close()

# ============================
# Boxplot comparison
# ============================
for col in num_raw.columns:
    plt.figure(figsize=(7,5))
    sns.boxplot(data=pd.DataFrame({
        "Before": num_raw[col],
        "After": num_clean[col] if col in num_clean else np.nan
    }))
    plt.title(f"Boxplot: Before vs After Cleaning ({col})")
    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, f"boxplot_{col}.png"))
    plt.close()

# ============================
# Row count comparison
# ============================
plt.figure(figsize=(6,5))
plt.bar(["Rows Raw", "Rows Clean"], [rows_raw, rows_clean])
plt.title("Rows Before vs After Cleaning")
plt.ylabel("Row Count")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "row_count_comparison.png"))
plt.close()

# ============================
# Empty column comparison
# ============================
plt.figure(figsize=(6,5))
plt.bar(["Empty Raw", "Empty Clean"], [empty_cols_raw, empty_cols_clean])
plt.title("Empty Columns Before vs After")
plt.ylabel("Column Count")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "empty_column_comparison.png"))
plt.close()

print("\nAll plots and CSV files saved to:", OUTPUT_DIR)
