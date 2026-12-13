
import pandas as pd

# Load Products dataset
df = pd.read_csv("data/raw/olist_products_dataset.csv")

# First 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# Dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Dataset information
print("\nDATASET INFORMATION")
df.info()

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Unique products
print("\nUNIQUE PRODUCTS")
print(df["product_id"].nunique())

# Unique product categories
print("\nUNIQUE PRODUCT CATEGORIES")
print(df["product_category_name"].nunique())



# Check missing values row by row

print("\nMISSING VALUE INVESTIGATION")

missing_rows = df[df.isnull().any(axis=1)]

print("Total rows containing missing values:",
      len(missing_rows))

print("\nMissing values by column:")
print(missing_rows.isnull().sum())

# Check whether all 610 category-missing
# products also have missing description fields

print("\nMISSING CATEGORY ANALYSIS")

category_missing = df[df["product_category_name"].isnull()]

print("Missing category records:", len(category_missing))

print("\nFirst 5 missing category records:")
print(category_missing.head())




# Find products with missing physical attributes

print("\nPRODUCTS WITH MISSING WEIGHT")

missing_weight = df[df["product_weight_g"].isnull()]

print(missing_weight)

print("\nPRODUCTS WITH MISSING DIMENSIONS")

missing_dimensions = df[
    df[
        [
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].isnull().any(axis=1)
]

print(missing_dimensions)
