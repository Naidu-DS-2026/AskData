
import pandas as pd

# Load Orders dataset
df = pd.read_csv("data/raw/olist_orders_dataset.csv")

# 1. Display first 5 records
print("\nFIRST 5 RECORDS")
print(df.head())

# 2. Display dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# 3. Display column information
print("\nCOLUMN INFORMATION")
print(df.info())

# 4. Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 6. Check unique order IDs
print("\nUNIQUE ORDER IDs")
print(df["order_id"].nunique())


# Detailed missing value analysis

missing = df.isnull().sum()

print("\nMissing Values by Column:")
print(missing)

print("\nMissing Value Percentage:")

missing_percentage = (df.isnull().sum() / len(df)) * 100

print(missing_percentage.round(2))


df.dropna(inplace=True)
