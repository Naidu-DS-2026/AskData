
import pandas as pd
import os

PROCESSED_PATH = "data/processed"

files = [
    "orders_cleaned.csv",
    "customers_cleaned.csv",
    "order_items_cleaned.csv",
    "products_cleaned.csv",
    "sellers_cleaned.csv",
    "payments_cleaned.csv",
    "reviews_cleaned.csv",
    "geolocation_cleaned.csv",
    "category_translation_cleaned.csv"
]

print("\nFINAL DATASET VERIFICATION")

for file in files:

    path = os.path.join(PROCESSED_PATH, file)

    if os.path.exists(path):

        df = pd.read_csv(path)

        print(f"\nDataset: {file}")
        print("Rows:", len(df))
        print("Columns:", len(df.columns))
        print("Duplicates:", df.duplicated().sum())

    else:
        print(f"\nFILE NOT FOUND: {file}")

print("\nVERIFICATION PROCESS COMPLETED")
