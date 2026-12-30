
def validate_data(df):

    print("\nStarting data validation...")

    # Check whether data is empty
    if df.empty:
        raise ValueError("Dataset is empty!")

    # Check for missing values
    if df.isnull().sum().sum() > 0:
        raise ValueError("Missing values found!")

    # Check for duplicate records
    if df.duplicated().sum() > 0:
        raise ValueError("Duplicate records found!")

    # Check required columns
    required_columns = [
        "order_id",
        "customer_id",
        "product",
        "quantity",
        "unit_price",
        "total_sales"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    print("Data validation successful!")

    return True
