
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, text

# Load environment variables
load_dotenv()

# PostgreSQL connection
connection_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USERNAME"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)


# Test database connection
def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database();")
            )
            print("Connected Database:", result.scalar())
            print("AskMyData database connection successful!")

    except Exception as e:
        print("Database connection failed:", e)


if __name__ == "__main__":
    test_connection()
