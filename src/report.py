#6
from pathlib import Path


def generate_report(results):

    output_path = Path("output")

    output_path.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path = output_path / "sales_report.txt"

    with open(
        file_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write("SALES DATA ANALYSIS REPORT\n")

        file.write("=" * 40 + "\n\n")

        file.write(
            f"Total Revenue: {results['total_revenue']:.2f}\n"
        )

        file.write(
            f"Total Profit: {results['total_profit']:.2f}\n"
        )

        file.write(
            f"Total Orders: {results['total_orders']}\n"
        )

        file.write(
            f"Total Quantity Sold: {results['total_quantity']}\n"
        )

        file.write(
            f"Average Revenue: {results['average_revenue']:.2f}\n\n"
        )

        file.write("PRODUCT-WISE REVENUE\n")

        file.write("-" * 30 + "\n")

        file.write(
            results["product_sales"].to_string()
        )

        file.write("\n\nCITY-WISE REVENUE\n")

        file.write("-" * 30 + "\n")

        file.write(
            results["city_sales"].to_string()
        )

        file.write("\n\nCATEGORY-WISE REVENUE\n")

        file.write("-" * 30 + "\n")

        file.write(
            results["category_sales"].to_string()
        )

        file.write("\n\nMONTHLY REVENUE\n")

        file.write("-" * 30 + "\n")

        file.write(
            results["monthly_sales"].to_string()
        )

    print("Report generated:", file_path)