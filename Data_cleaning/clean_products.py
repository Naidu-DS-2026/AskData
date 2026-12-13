
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_products_dataset.csv")
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicate records
df = df.drop_duplicates()

# Convert product dimensions to numeric
numeric_columns = [
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty",
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Investigate missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check invalid physical attributes
physical_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

print("\nZERO OR NEGATIVE PHYSICAL VALUES")

for col in physical_columns:
    print(col, (df[col] <= 0).sum())

# Fill missing descriptive values with suitable defaults
df["product_category_name"] = (
    df["product_category_name"].fillna("unknown")
)

# Keep numerical descriptive and physical attributes missing
# where their actual values are unknown.

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "products_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Final missing values:")
print(check.isnull().sum())
print("Final duplicates:", check.duplicated().sum())
print("Saved file:", output_file)
