
import pandas as pd
import os

# Define project paths
RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

# Create processed folder if it doesn't exist
os.makedirs(PROCESSED_PATH, exist_ok=True)

print("Data cleaning pipeline initialized successfully!")



# Load Orders dataset

orders = pd.read_csv(
    os.path.join(RAW_PATH, "olist_orders_dataset.csv")
)

# Display first 5 records
print("\nORDERS DATASET")
print(orders.head())

# Dataset shape
print("\nDATASET SHAPE")
print(orders.shape)

# Missing values
print("\nMISSING VALUES")
print(orders.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS")
print(orders.duplicated().sum())



# Investigate order status

print("\nORDER STATUS DISTRIBUTION")

print(orders["order_status"].value_counts())


# Missing values by order status

print("\nMISSING VALUES BY ORDER STATUS")

missing_analysis = orders.groupby("order_status")[
    [
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]
].apply(lambda group: group.isnull().sum())

print(missing_analysis)



# Investigate delivered orders with missing dates

delivered_missing = orders[
    (orders["order_status"] == "delivered") &
    (
        orders["order_delivered_customer_date"].isnull() |
        orders["order_delivered_carrier_date"].isnull()
    )
]

print("\nDELIVERED ORDERS WITH MISSING DATES")

print("Total records:", len(delivered_missing))

print(
    delivered_missing[
        [
            "order_id",
            "order_status",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)



# Convert date columns into datetime format

date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column],
        errors="coerce"
    )

# Verify data types

print("\nUPDATED DATA TYPES")

print(orders[date_columns].dtypes)

# Verify missing values

print("\nMISSING VALUES AFTER CONVERSION")

print(orders[date_columns].isnull().sum())



# Save cleaned Orders dataset

output_file = os.path.join(
    PROCESSED_PATH,
    "orders_cleaned.csv"
)

orders.to_csv(output_file, index=False)

print("\nCLEANED DATASET SAVED SUCCESSFULLY!")

print("File location:", output_file)

print("Final dataset shape:", orders.shape)
