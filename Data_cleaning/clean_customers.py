
import pandas as pd
import os

# File paths
RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_customers_dataset.csv")
)

print("ORIGINAL DATASET SHAPE:", df.shape)

# Remove exact duplicate records
df = df.drop_duplicates()

# Convert ZIP code prefix into string
df["customer_zip_code_prefix"] = (
    df["customer_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

# Validate required columns
print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nUNIQUE CUSTOMER RECORDS:",
      df["customer_id"].nunique())

print("\nUNIQUE ACTUAL CUSTOMERS:",
      df["customer_unique_id"].nunique())

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "customers_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file, dtype={
    "customer_zip_code_prefix": str
})

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Saved file:", output_file)
print("Final duplicates:", check.duplicated().sum())
