import pandas as pd
import numpy as np

def compute_and_save_metrics_with_status(tasks_csv, usage_csv, output_csv):
    # Load tasks
    df_tasks = pd.read_csv(tasks_csv)
    
    # Ensure required columns
    for col in ["disk_io_request", "reserved", "status"]:
        if col not in df_tasks.columns:
            df_tasks[col] = 0 if col != "status" else "Unknown"
    
    # Convert numeric columns
    numeric_cols = ["disk_io_request", "reserved", "start_time", "end_time", "plan_cpu", "plan_mem", "cpu_usage", "mem_usage"]
    for col in numeric_cols:
        if col in df_tasks.columns:
            df_tasks[col] = pd.to_numeric(df_tasks[col], errors="coerce")
    
    # Drop rows with invalid timestamps
    df_tasks = df_tasks.dropna(subset=["start_time", "end_time"])
    df_tasks["runtime"] = df_tasks["end_time"] - df_tasks["start_time"]
    
    # Load usage
    df_usage = pd.read_csv(usage_csv)
    for col in ["cpu_util", "mem_util", "disk_io"]:
        if col not in df_usage.columns:
            df_usage[col] = 0
        df_usage[col] = pd.to_numeric(df_usage[col], errors="coerce")
    
    # Aggregate usage per machine
    df_usage_agg = df_usage.groupby("machine_id").agg(
        cpu_mean=("cpu_util", "mean"),
        mem_mean=("mem_util", "mean"),
        io_mean=("disk_io", "mean"),
        cpu_burstiness=("cpu_util", lambda x: x.std()/x.mean() if x.mean() != 0 else 0),
        io_burstiness=("disk_io", lambda x: x.std()/x.mean() if x.mean() != 0 else 0)
    ).reset_index()
    
    # Merge metrics
    df_metrics = df_tasks.merge(df_usage_agg, on="machine_id", how="left")
    
    # Fill missing numeric values with 0
    fill_cols = ["cpu_mean","mem_mean","io_mean","cpu_burstiness","io_burstiness"]
    for col in fill_cols:
        df_metrics[col] = df_metrics[col].fillna(0)
    
    # Latency = runtime
    df_metrics["latency"] = df_metrics["runtime"]
    
    # ---------------- Fill status column ----------------
    # If any usage exists for the machine, set status to 'Running', else 'Terminated'
    df_metrics["status"] = np.where(df_metrics["cpu_mean"] + df_metrics["mem_mean"] + df_metrics["io_mean"] > 0,
                                    "Running", "Terminated")
    
    # Save CSV
    df_metrics.to_csv(output_csv, index=False)
    print(f"Saved full per-task metrics with status to: {output_csv} ({len(df_metrics)} tasks)")
    
    return df_metrics

# ---------------- Example usage ----------------
TASKS_CSV = "/Users/samanneupane/Pictures/Python/visabot/clean_batch_instance_part_1.csv"
USAGE_CSV = "/Users/samanneupane/Pictures/Python/visabot/clean_container_usage_part_1.csv"
OUTPUT_CSV = "/Users/samanneupane/Pictures/Python/visabot/per_task_metrics_full_with_status.csv"

df_final = compute_and_save_metrics_with_status(TASKS_CSV, USAGE_CSV, OUTPUT_CSV)
print(df_final[["disk_io_request","reserved","runtime","cpu_mean","mem_mean","io_mean","latency","status"]].head())
