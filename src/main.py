#7
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from data_loader import load_dataset
from data_cleaning import clean_dataset
from analysis import perform_analysis
from visualization import generate_charts
from api_handler import fetch_api_data
from report import generate_report


def main():

    print("=" * 40)

    print("PYTHON DATA ANALYSIS APPLICATION")

    print("=" * 40)

    # 1. Load dataset
    df = load_dataset("data/sales.csv")

    # 2. Clean dataset
    cleaned_df = clean_dataset(df)

    # 3. Save cleaned dataset
    Path("output").mkdir(
        parents=True,
        exist_ok=True
    )

    cleaned_df.to_csv(
        "output/cleaned_sales.csv",
        index=False
    )

    # 4. Perform analysis
    results = perform_analysis(cleaned_df)

    # 5. Display results
    print("\nTOTAL REVENUE:")
    print(results["total_revenue"])

    print("\nTOTAL PROFIT:")
    print(results["total_profit"])

    print("\nBEST SELLING PRODUCTS:")
    print(results["product_sales"])

    print("\nCITY-WISE REVENUE:")
    print(results["city_sales"])

    # 6. Generate charts
    generate_charts(cleaned_df, results)

    # 7. Fetch external API data
    api_data = fetch_api_data()

    print("\nAPI DATA:")
    print(api_data.head())

    # 8. Generate report
    generate_report(results)

    print("\nAPPLICATION COMPLETED SUCCESSFULLY")


if __name__ == "__main__":

    main()