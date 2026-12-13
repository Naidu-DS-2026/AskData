
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(RAW_PATH, "olist_order_reviews_dataset.csv")
)

print("ORIGINAL SHAPE:", df.shape)

# Remove exact duplicates
df = df.drop_duplicates()

# Convert date columns
date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for col in date_columns:
    df[col] = pd.to_datetime(
        df[col],
        errors="coerce"
    )

# Validate review scores
print("\nREVIEW SCORE DISTRIBUTION")
print(df["review_score"].value_counts().sort_index())

print("\nINVALID REVIEW SCORES")
print(
    (~df["review_score"].between(1, 5)).sum()
)

# Missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Average rating
print("\nAVERAGE REVIEW SCORE")
print(df["review_score"].mean())

# Positive, neutral and negative reviews
print("\nCUSTOMER SATISFACTION")

print("Positive:", df["review_score"].isin([4, 5]).sum())
print("Neutral:", (df["review_score"] == 3).sum())
print("Negative:", df["review_score"].isin([1, 2]).sum())

# Replace missing comments with empty strings
df["review_comment_title"] = (
    df["review_comment_title"].fillna("")
)

df["review_comment_message"] = (
    df["review_comment_message"].fillna("")
)

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "reviews_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(output_file)

print("\nCLEANING COMPLETED SUCCESSFULLY")
print("Final shape:", check.shape)
print("Final duplicates:", check.duplicated().sum())
print("Final missing values:")
print(check.isnull().sum())
print("Saved file:", output_file)
