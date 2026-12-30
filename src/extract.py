
import pandas as pd
import logging
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Raw dataset location
RAW_FILE = BASE_DIR / "data" / "raw" / "sales_data.csv"


def extract_data():

    try:
        print("Starting data extraction...")

        # Check whether file exists
        if not RAW_FILE.exists():
            raise FileNotFoundError("Sales dataset not found!")

        # Read CSV file
        df = pd.read_csv(RAW_FILE)

        # Display extracted data
        print("\nData extracted successfully!")

        print("\nFirst 5 records:")
        print(df.head())

        print("\nTotal records:", len(df))

        print("\nTotal columns:", len(df.columns))

        return df

    except Exception as e:

        print("Extraction failed:", e)

        raise


# Execute extraction
if __name__ == "__main__":

    data = extract_data()
