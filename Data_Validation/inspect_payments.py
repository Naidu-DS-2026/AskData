
import pandas as pd

# Load Payments dataset
df = pd.read_csv("data/raw/olist_order_payments_dataset.csv")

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

# Unique orders
print("\nUNIQUE ORDERS")
print(df["order_id"].nunique())

# Payment methods
print("\nPAYMENT METHODS")
print(df["payment_type"].value_counts())

# Payment statistics
print("\nPAYMENT VALUE ANALYSIS")
print(df["payment_value"].describe())



# 1. Count zero-value payment records

print("\nZERO VALUE PAYMENTS")

zero_payments = df[df["payment_value"] == 0]

print("Zero payment records:", len(zero_payments))

print("\nZero payment details:")
print(zero_payments.head(10))


# 2. Count orders with multiple payment records

print("\nMULTIPLE PAYMENT RECORDS")

payment_count = df.groupby("order_id").size()

multiple_payments = payment_count[payment_count > 1]

print("Orders with multiple payment records:",
      len(multiple_payments))

print("\nTop 10 orders by payment records:")
print(payment_count.sort_values(ascending=False).head(10))


# 3. Payment method distribution percentage

print("\nPAYMENT METHOD PERCENTAGE")

print(
    (df["payment_type"].value_counts(normalize=True) * 100)
    .round(2)
)
