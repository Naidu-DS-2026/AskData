
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Database connection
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

# Load cleaned Orders CSV
file_path = "data/processed/orders_cleaned.csv"

df = pd.read_csv(
    file_path,
    parse_dates=[
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
)

print("ORDERS DATA LOADED")
print("Dataset Shape:", df.shape)

try:
    # Load into PostgreSQL
    with engine.begin() as connection:
        df.to_sql(
            name="orders",
            con=connection,
            if_exists="fail",
            index=False,
            chunksize=1000,
            method="multi"
        )

    # Verify record count
    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM orders")
        ).scalar()

    print("\nORDERS TABLE CREATED SUCCESSFULLY!")
    print("Records in PostgreSQL:", count)

except Exception as e:
    print("ERROR:", e)

finally:
    engine.dispose()
