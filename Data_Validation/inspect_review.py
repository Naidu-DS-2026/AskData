
import pandas as pd

# Load Reviews dataset
df = pd.read_csv("data/raw/olist_order_reviews_dataset.csv")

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

# Unique orders
print("\nUNIQUE ORDERS")
print(df["order_id"].nunique())

# Review score distribution
print("\nREVIEW SCORE DISTRIBUTION")
print(df["review_score"].value_counts().sort_index())

# Average review score
print("\nAVERAGE REVIEW SCORE")
print(df["review_score"].mean())



# Customer satisfaction analysis

positive = df[df["review_score"].isin([4, 5])]

neutral = df[df["review_score"] == 3]

negative = df[df["review_score"].isin([1, 2])]

total = len(df)

print("\nCUSTOMER SATISFACTION ANALYSIS")

print("Positive Reviews:", len(positive))
print("Neutral Reviews:", len(neutral))
print("Negative Reviews:", len(negative))

print("\nSATISFACTION PERCENTAGES")

print("Positive:",
      round(len(positive) / total * 100, 2), "%")

print("Neutral:",
      round(len(neutral) / total * 100, 2), "%")

print("Negative:",
      round(len(negative) / total * 100, 2), "%")


# Most common review rating

print("\nMOST COMMON REVIEW RATING")

print(df["review_score"].mode()[0])
