PROFIT_MARGIN = 0.30


def perform_analysis(df):

    total_revenue = float(df["Revenue"].sum())

    total_profit = total_revenue * PROFIT_MARGIN

    total_orders = int(len(df))

    total_quantity = int(df["Quantity"].sum())

    average_revenue = float(df["Revenue"].mean()) if total_orders else 0.0

    product_sales = (
        df.groupby("Product")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    city_sales = (
        df.groupby("City")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    category_sales = (
        df.groupby("Category")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    monthly_sales = (
        df.groupby(df["Date"].dt.to_period("M"))["Revenue"]
        .sum()
        .sort_index()
    )

    return {
        "total_revenue": total_revenue,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "average_revenue": average_revenue,
        "product_sales": product_sales,
        "city_sales": city_sales,
        "category_sales": category_sales,
        "monthly_sales": monthly_sales,
    }
