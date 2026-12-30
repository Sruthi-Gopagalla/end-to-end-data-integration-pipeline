
from extract import extract_data
from transform import transform_data
from validate import validate_data
from db_connection import engine
from sqlalchemy import text


def run_pipeline():

    print("========== ETL PIPELINE STARTED ==========")

    # Step 1: Extract
    print("\nStep 1: Extracting data...")
    df = extract_data()

    # Step 2: Transform
    print("\nStep 2: Transforming data...")
    clean_df = transform_data(df)

    # Step 3: Validate
    print("\nStep 3: Validating data...")
    validate_data(clean_df)

    # Step 4: Load into MySQL
    print("\nStep 4: Loading data into MySQL...")

    with engine.begin() as connection:

        # Remove old records
        connection.execute(text("DELETE FROM sales"))

        # Insert fresh records
        clean_df.to_sql(
            name="sales",
            con=connection,
            if_exists="append",
            index=False
        )

    print("\nData loaded successfully into MySQL!")

    print("\n========== ETL PIPELINE COMPLETED ==========")

    return clean_df


if __name__ == "__main__":
    run_pipeline()
