
import pandas as pd

# Load Category Translation dataset
df = pd.read_csv(
    "data/raw/product_category_name_translation.csv"
)

# First 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# Dataset shape
print("\nDATASET SHAPE")
print(df.shape)

# Dataset information
df.info()

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Unique Portuguese categories
print("\nUNIQUE PORTUGUESE CATEGORIES")
print(df["product_category_name"].nunique())

# Unique English categories
print("\nUNIQUE ENGLISH CATEGORIES")
print(df["product_category_name_english"].nunique())
