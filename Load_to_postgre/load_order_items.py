
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# 1. Database connection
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

# 2. Load cleaned CSV
file_path = "data/processed/order_items_cleaned.csv"

df = pd.read_csv(
    file_path,
    parse_dates=["shipping_limit_date"]
)

print("ORDER ITEMS DATA LOADED")
print("Dataset Shape:", df.shape)

try:
    # 3. Load into PostgreSQL
    with engine.begin() as connection:
        df.to_sql(
            name="order_items",
            con=connection,
            if_exists="fail",
            index=False,
            chunksize=1000,
            method="multi"
        )

    # 4. Verify record count
    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM order_items")
        ).scalar()

    print("\nORDER ITEMS TABLE CREATED SUCCESSFULLY!")
    print("Records in PostgreSQL:", count)

except Exception as e:
    print("ERROR:", e)

finally:
    engine.dispose()
