
import pandas as pd
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from dotenv import load_dotenv
from pathlib import Path
import os

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Database settings
DB_HOST = os.getenv("DB_HOST")
DB_PORT = int(os.getenv("DB_PORT", 3306))
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

# Create database connection
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

engine = create_engine(connection_url)

def test_connection():
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT DATABASE(), @@hostname, @@port, @@server_uuid")
        )

        details = result.fetchone()

        print("Connected successfully!")
        print("Database:", details[0])
        print("Host:", details[1])
        print("Port:", details[2])
        print("Server ID:", details[3])


if __name__ == "__main__":
    test_connection()

    with engine.connect() as connection:
        result = connection.execute(text("SELECT COUNT(*) FROM sales"))
        count = result.scalar()

        print("Total records in MySQL:", count)

        df = pd.read_sql("SELECT * FROM sales", engine)

    print("\nSales data from MySQL:")
    print(df)

    print("\nTotal rows:", len(df))