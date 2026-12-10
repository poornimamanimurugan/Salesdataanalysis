from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


def generate_charts(df, results):

    output_path = Path("output")

    output_path.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(8, 5))

    results["product_sales"].plot(kind="bar", color="steelblue")

    plt.title("Revenue by Product")

    plt.ylabel("Revenue")

    plt.tight_layout()

    plt.savefig(output_path / "product_sales.png")

    plt.close()

    plt.figure(figsize=(8, 5))

    results["city_sales"].plot(kind="bar", color="seagreen")

    plt.title("Revenue by City")

    plt.ylabel("Revenue")

    plt.tight_layout()

    plt.savefig(output_path / "city_sales.png")

    plt.close()

    plt.figure(figsize=(8, 5))

    results["monthly_sales"].plot(kind="line", marker="o", color="darkorange")

    plt.title("Monthly Revenue")

    plt.ylabel("Revenue")

    plt.tight_layout()

    plt.savefig(output_path / "monthly_sales.png")

    plt.close()

    print("Charts generated in:", output_path)
