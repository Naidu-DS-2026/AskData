
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_sellers_dataset.csv")
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicates
df = df.drop_duplicates()

# Convert ZIP code into string
df["seller_zip_code_prefix"] = (
    df["seller_zip_code_prefix"]
    .astype(str)
    .str.zfill(5)
)

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Unique sellers
print("\nUNIQUE SELLERS")
print(df["seller_id"].nunique())

# Unique states
print("\nUNIQUE STATES")
print(df["seller_state"].nunique())

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "sellers_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(
    output_file,
    dtype={"seller_zip_code_prefix": str}
)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Final duplicates:", check.duplicated().sum())
print("Saved file:", output_file)
