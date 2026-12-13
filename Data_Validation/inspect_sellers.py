
import pandas as pd

# Load Sellers dataset
df = pd.read_csv("data/raw/olist_sellers_dataset.csv")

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

# Unique sellers
print("\nUNIQUE SELLERS")
print(df["seller_id"].nunique())

# Top 10 seller states
print("\nTOP 10 SELLER STATES")
print(df["seller_state"].value_counts().head(10))

# Top 10 seller cities
print("\nTOP 10 SELLER CITIES")
print(df["seller_city"].value_counts().head(10))
