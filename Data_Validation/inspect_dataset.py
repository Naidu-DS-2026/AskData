
import os
import pandas as pd

# Dataset folder location
data_path = "data/raw"

# Get all CSV files
files = [f for f in os.listdir(data_path) if f.endswith(".csv")]

print("Total CSV files:", len(files))
print("\nDataset Files:\n")

# Display each file and its columns
for file in files:

    file_path = os.path.join(data_path, file)

    df = pd.read_csv(file_path)

    print("-----------------------------------")
    print("File Name:", file)
    print("Number of Rows:", df.shape[0])
    print("Number of Columns:", df.shape[1])
    print("Columns:", list(df.columns))



