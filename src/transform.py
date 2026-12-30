
import pandas as pd

def transform_data(df):

    print("Starting data transformation...")

    # Remove duplicate records
    df = df.drop_duplicates()

    # Remove rows with missing values
    df = df.dropna()

    # Convert order_date into date format
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Calculate total sales
    df["total_sales"] = df["quantity"] * df["unit_price"]

    print("\nData transformation completed!")

    print("\nTransformed data:")
    print(df.head())

    print("\nTotal records after cleaning:", len(df))

    return df
