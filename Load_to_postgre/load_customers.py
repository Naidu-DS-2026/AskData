
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# --------------------------------
# 1. Database Connection
# --------------------------------

load_dotenv()

connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USERNAME"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

# --------------------------------
# 2. Load Cleaned CSV
# --------------------------------

file_path = "data/processed/customers_cleaned.csv"

df = pd.read_csv(
    file_path,
    dtype={"customer_zip_code_prefix": "string"}
)

print("CUSTOMERS DATA LOADED")
print("Dataset Shape:", df.shape)

# --------------------------------
# 3. Load Data into PostgreSQL
# --------------------------------

try:

    with engine.begin() as connection:

        df.to_sql(
            name="customers",
            con=connection,
            if_exists="fail",
            index=False,
            chunksize=1000,
            method="multi"
        )

    print("\nCUSTOMERS TABLE CREATED SUCCESSFULLY!")

    # --------------------------------
    # 4. Verify Database Records
    # --------------------------------

    with engine.connect() as connection:

        result = connection.execute(
            text("SELECT COUNT(*) FROM customers")
        )

        count = result.scalar()

        print("Records in PostgreSQL:", count)

except Exception as e:

    print("ERROR:", e)

finally:
    engine.dispose()
