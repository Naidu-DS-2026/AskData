
import pandas as pd

# Load Customers dataset
df = pd.read_csv("data/raw/olist_customers_dataset.csv")

# 1. First five records
print("\nFIRST 5 RECORDS")
print(df.head())

# 2. Dataset dimensions
print("\nDATASET SHAPE")
print(df.shape)

# 3. Column information
print("\nDATASET INFORMATION")
df.info()

# 4. Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# 5. Duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# 6. Unique customer IDs
print("\nUNIQUE CUSTOMER IDs")
print(df["customer_id"].nunique())

# 7. Unique actual customers
print("\nUNIQUE ACTUAL CUSTOMERS")
print(df["customer_unique_id"].nunique())



# 1. Count unique customer records
print("\nUNIQUE CUSTOMER RECORDS")

print(df["customer_id"].nunique())


# 2. Count actual unique customers
print("\nUNIQUE ACTUAL CUSTOMERS")

print(df["customer_unique_id"].nunique())


# 3. Find top 10 states by customer records
print("\nTOP 10 CUSTOMER STATES")

print(
    df["customer_state"]
    .value_counts()
    .head(10)
)


# 4. Find top 10 cities by customer records
print("\nTOP 10 CUSTOMER CITIES")

print(
    df["customer_city"]
    .value_counts()
    .head(10)
)



# Top 10 states
print("\nTOP 10 CUSTOMER STATES")

top_states = df["customer_state"].value_counts().head(10)

print(top_states)


# Top 10 cities
print("\nTOP 10 CUSTOMER CITIES")

top_cities = df["customer_city"].value_counts().head(10)

print(top_cities)
