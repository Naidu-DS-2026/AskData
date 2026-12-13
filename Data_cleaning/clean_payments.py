
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_order_payments_dataset.csv")
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicate records
df = df.drop_duplicates()

# Correct data types
df["payment_sequential"] = pd.to_numeric(
    df["payment_sequential"], errors="coerce"
).astype("Int64")

df["payment_installments"] = pd.to_numeric(
    df["payment_installments"], errors="coerce"
).astype("Int64")

df["payment_value"] = pd.to_numeric(
    df["payment_value"], errors="coerce"
)

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Payment methods
print("\nPAYMENT METHODS")
print(df["payment_type"].value_counts())

# Zero and negative payments
print("\nZERO VALUE PAYMENTS")
print((df["payment_value"] == 0).sum())

print("\nNEGATIVE PAYMENTS")
print((df["payment_value"] < 0).sum())

# Negative installments
print("\nINVALID INSTALLMENTS")
print((df["payment_installments"] <= 0).sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "payments_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Final duplicates:", check.duplicated().sum())
print("Saved file:", output_file)
