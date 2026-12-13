
import pandas as pd
import os

RAW_PATH = "data/raw"
PROCESSED_PATH = "data/processed"

os.makedirs(PROCESSED_PATH, exist_ok=True)

# Load dataset
df = pd.read_csv(
    os.path.join(
        RAW_PATH,
        "olist_geolocation_dataset.csv"
    ),
    dtype={"geolocation_zip_code_prefix": str}
)

print("ORIGINAL SHAPE:", df.shape)

# Convert ZIP code to 5-character string
df["geolocation_zip_code_prefix"] = (
    df["geolocation_zip_code_prefix"].str.zfill(5)
)

# Convert coordinates to numeric
df["geolocation_lat"] = pd.to_numeric(
    df["geolocation_lat"], errors="coerce"
)

df["geolocation_lng"] = pd.to_numeric(
    df["geolocation_lng"], errors="coerce"
)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check invalid coordinates
invalid_lat = ~df["geolocation_lat"].between(-90, 90)

invalid_lng = ~df["geolocation_lng"].between(-180, 180)

print("\nINVALID LATITUDE:", invalid_lat.sum())
print("INVALID LONGITUDE:", invalid_lng.sum())

# Remove exact duplicate records
before = len(df)

df = df.drop_duplicates()

removed = before - len(df)

print("\nDUPLICATE RECORDS REMOVED:", removed)

# Save cleaned dataset
output_file = os.path.join(
    PROCESSED_PATH,
    "geolocation_cleaned.csv"
)

df.to_csv(output_file, index=False)

# Final validation
check = pd.read_csv(
    output_file,
    dtype={"geolocation_zip_code_prefix": str}
)

print("\nCLEANING COMPLETED SUCCESSFULLY")

print("Final shape:", check.shape)

print("Final duplicates:", check.duplicated().sum())

print("Final missing values:")
print(check.isnull().sum())

print("Saved file:", output_file)
