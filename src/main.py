import sys
from pathlib import Path

# Add src folder to Python path
BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from etl_pipeline import run_pipeline
from analysis import analyze_sales
from visualization import create_visualizations


def main():

    print("\n========== AUTOMATED DATA PIPELINE ==========")

    # Step 1: ETL Pipeline
    print("\nSTEP 1: Running ETL Pipeline")
    run_pipeline()

    # Step 2: Sales Analysis
    print("\nSTEP 2: Running Sales Analysis")
    analyze_sales()

    # Step 3: Visualizations
    print("\nSTEP 3: Creating Visualizations")
    create_visualizations()

    print("\n========== PROJECT COMPLETED ==========")


if __name__ == "__main__":
    main()