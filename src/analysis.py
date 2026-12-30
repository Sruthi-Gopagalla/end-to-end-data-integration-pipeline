import pandas as pd
from db_connection import engine

def analyze_sales():

    print("========== SALES ANALYSIS ==========")

    # Read sales data from MySQL
    df = pd.read_sql("SELECT * FROM sales", engine)

    # 1. Total Orders
    print("\nTotal Orders:", len(df))

    # 2. Total Revenue
    print("Total Revenue:", df["total_sales"].sum())

    # 3. Total Quantity Sold
    print("Total Quantity Sold:", df["quantity"].sum())

    # 4. Category-wise Sales
    print("\nCategory-wise Sales:")
    print(df.groupby("category")["total_sales"].sum())

    # 5. Product-wise Sales
    print("\nProduct-wise Sales:")
    print(df.groupby("product")["total_sales"].sum())

if __name__ == "__main__":
    analyze_sales()