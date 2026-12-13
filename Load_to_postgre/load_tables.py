
import os
import pandas as pd

from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# -----------------------------------
# 1. Database Connection
# -----------------------------------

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


# -----------------------------------
# 2. Reusable Function
# -----------------------------------

def load_csv_to_postgres(
    file_path,
    table_name,
    date_columns=None
):

    try:
        print(f"\nLoading {table_name}...")

        # Read CSV
        df = pd.read_csv(
            file_path,
            parse_dates=date_columns
        )

        print("Dataset Shape:", df.shape)

        # Load into PostgreSQL
        with engine.begin() as connection:

            df.to_sql(
                name=table_name,
                con=connection,
                if_exists="fail",
                index=False,
                chunksize=1000,
                method="multi"
            )

        # Verify record count
        with engine.connect() as connection:

            count = connection.execute(
                text(f'SELECT COUNT(*) FROM "{table_name}"')
            ).scalar()

        print(f"{table_name} table created successfully!")
        print("Records loaded:", count)

    except Exception as e:

        print(f"Error loading {table_name}:", e)


# -----------------------------------
# 3. Load Remaining Tables
# -----------------------------------

if __name__ == "__main__":

    load_csv_to_postgres(
        "data/processed/payments_cleaned.csv",
        "payments"
    )

    load_csv_to_postgres(
        "data/processed/reviews_cleaned.csv",
        "reviews",
        ["review_creation_date", "review_answer_timestamp"]
    )

    load_csv_to_postgres(
        "data/processed/geolocation_cleaned.csv",
        "geolocation"
    )

    load_csv_to_postgres(
        "data/processed/category_translation_cleaned.csv",
        "category_translation"
    )

    engine.dispose()
