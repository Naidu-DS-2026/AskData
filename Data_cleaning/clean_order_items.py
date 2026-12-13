
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_order_items_dataset.csv")
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicates
df = df.drop_duplicates()

# Convert shipping date
df["shipping_limit_date"] = pd.to_datetime(
    df["shipping_limit_date"],
    errors="coerce"
)

# Validate numeric columns
numeric_columns = [
    "price",
    "freight_value",
    "order_item_id"
]

print("\nNUMERIC DATA VALIDATION")
print(df[numeric_columns].describe())

# Check invalid values
print("\nZERO OR NEGATIVE PRICES:")
print((df["price"] <= 0).sum())

print("\nNEGATIVE FREIGHT VALUES:")
print((df["freight_value"] < 0).sum())

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicates
print("\nDUPLICATES:")
print(df.duplicated().sum())

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "order_items_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Saved file:", output_file)
print("Final duplicates:", check.duplicated().sum())
