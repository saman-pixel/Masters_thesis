import pandas as pd
import math
import os

def split_file(input_file, max_rows=10000):

    ext = os.path.splitext(input_file)[1].lower()

    # Load file depending on extension
    if ext == ".csv":
        df = pd.read_csv(input_file)
    elif ext in [".xlsx", ".xls"]:
        df = pd.read_excel(input_file)
    else:
        raise ValueError("Unsupported file type. Use CSV or Excel format.")

    # Calculate splitting
    total_rows = len(df)
    num_parts = math.ceil(total_rows / max_rows)

    print(f"Total rows: {total_rows}")
    print(f"Creating {num_parts} files...")

    # Create output files
    for i in range(num_parts):
        start_row = i * max_rows
        end_row = start_row + max_rows
        df_chunk = df.iloc[start_row:end_row]

        out_name = f"{input_file.replace(ext, '')}_part_{i+1}{ext}"

        if ext == ".csv":
            df_chunk.to_csv(out_name, index=False)
        else:
            df_chunk.to_excel(out_name, index=False)

        print(f"Saved: {out_name}")

    print("Splitting completed successfully!")

# Example usage
split_file("/Users/samanneupane/Downloads/alibaba-trace-2017/container_usage.csv", max_rows=40000)
