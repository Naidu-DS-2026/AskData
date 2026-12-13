
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "product_category_name_translation.csv"
    )
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicates
df = df.drop_duplicates()

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate Portuguese categories
print("\nDUPLICATE PORTUGUESE CATEGORIES:",
      df["product_category_name"].duplicated().sum())

# Check duplicate English categories
print("\nDUPLICATE ENGLISH CATEGORIES:",
      df["product_category_name_english"].duplicated().sum())

# Check unique categories
print("\nUNIQUE PORTUGUESE CATEGORIES:",
      df["product_category_name"].nunique())

print("UNIQUE ENGLISH CATEGORIES:",
      df["product_category_name_english"].nunique())

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "category_translation_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Final duplicates:", check.duplicated().sum())
print("Saved file:", output_file)
