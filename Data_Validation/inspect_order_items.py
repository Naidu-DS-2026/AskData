
import pandas as pd

# Load Order Items dataset
df = pd.read_csv("data/raw/olist_order_items_dataset.csv")

print("\nFIRST 5 RECORDS")
print(df.head())

print("\nDATASET SHAPE")
print(df.shape)

print("\nDATASET INFORMATION")
df.info()

print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nUNIQUE ORDERS")
print(df["order_id"].nunique())

print("\nUNIQUE PRODUCTS")
print(df["product_id"].nunique())

print("\nUNIQUE SELLERS")
print(df["seller_id"].nunique())



# Price analysis
print("\nPRICE ANALYSIS")

print("Average Price:", df["price"].mean())
print("Maximum Price:", df["price"].max())
print("Minimum Price:", df["price"].min())
print("Total Product Value:", df["price"].sum())


# Freight analysis
print("\nFREIGHT ANALYSIS")

print("Average Freight:", df["freight_value"].mean())
print("Total Freight:", df["freight_value"].sum())


# Items per order
print("\nITEMS PER ORDER")

items_per_order = df.groupby("order_id")["order_item_id"].count()

print("Average Items:", items_per_order.mean())
print("Maximum Items:", items_per_order.max())

# Orders containing maximum items
print("\nTOP 5 ORDERS BY ITEM COUNT")

print(items_per_order.sort_values(ascending=False).head(5))
