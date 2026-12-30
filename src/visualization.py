import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from db_connection import engine

BASE_DIR = Path(__file__).resolve().parent.parent
VISUAL_DIR = BASE_DIR / "visuals"
VISUAL_DIR.mkdir(exist_ok=True)

def create_visualizations():

    print("========== SALES VISUALIZATION ==========")

    df = pd.read_sql("SELECT * FROM sales", engine)

    # 1. Category-wise Sales Chart
    category_sales = df.groupby("category")["total_sales"].sum()

    category_sales.plot(kind="bar", title="Category-wise Sales")
    plt.xlabel("Category")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(VISUAL_DIR / "category_sales.png")
    plt.show()
    plt.close()

    # 2. Product-wise Sales Chart
    product_sales = df.groupby("product")["total_sales"].sum()

    product_sales.plot(kind="bar", title="Product-wise Sales")
    plt.xlabel("Product")
    plt.ylabel("Revenue")
    plt.tight_layout()
    plt.savefig(VISUAL_DIR / "product_sales.png")
    plt.show()
    plt.close()

    # 3. Sales Distribution Pie Chart
    category_sales.plot(
        kind="pie",
        autopct="%1.1f%%",
        title="Sales Distribution"
    )
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig(VISUAL_DIR / "sales_distribution.png")
    plt.show()
    plt.close()

    print("\nAll 3 charts created successfully!")
    print("Charts saved in:", VISUAL_DIR)

if __name__ == "__main__":
    create_visualizations()