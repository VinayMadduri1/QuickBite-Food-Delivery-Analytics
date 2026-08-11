"""Clean and explore the fictional QuickBite dataset with Pandas.

Run from the food-delivery-analytics folder:
    py -m pip install pandas matplotlib seaborn
    py python/clean_and_analyze.py

Charts are saved in python/outputs. The cleaned order-level file is saved in data.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"
OUTPUT_FOLDER = Path(__file__).resolve().parent / "outputs"


def show_data_quality(table_name, dataframe):
    """Print beginner-friendly missing-value and duplicate checks."""
    print(f"\n--- {table_name.upper()} DATA QUALITY CHECK ---")
    print("Missing values:")
    print(dataframe.isnull().sum())
    print(f"Duplicate rows: {dataframe.duplicated().sum()}")


def clean_text_columns(dataframe):
    """Remove extra spaces from text fields."""
    text_columns = dataframe.select_dtypes(include="object").columns
    for column in text_columns:
        dataframe[column] = dataframe[column].str.strip()
    return dataframe


def save_chart(filename):
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / filename, dpi=150, bbox_inches="tight")
    plt.close()


def main():
    OUTPUT_FOLDER.mkdir(exist_ok=True)
    sns.set_theme(style="whitegrid", palette="Set2")

    # 1. Load CSV files with Pandas.
    customers = pd.read_csv(DATA_FOLDER / "customers.csv", parse_dates=["signup_date"])
    restaurants = pd.read_csv(DATA_FOLDER / "restaurants.csv")
    partners = pd.read_csv(DATA_FOLDER / "delivery_partners.csv")
    orders = pd.read_csv(DATA_FOLDER / "orders.csv", parse_dates=["order_date"])

    # 2. Check data quality before cleaning.
    for name, table in {
        "customers": customers,
        "restaurants": restaurants,
        "delivery_partners": partners,
        "orders": orders,
    }.items():
        show_data_quality(name, table)

    # 3. Simple cleaning steps.
    customers = clean_text_columns(customers).drop_duplicates()
    restaurants = clean_text_columns(restaurants).drop_duplicates()
    partners = clean_text_columns(partners).drop_duplicates()
    orders = clean_text_columns(orders).drop_duplicates()

    # Cancelled orders do not have delivery time or a customer rating. This is valid,
    # so we keep these values blank instead of replacing them with zero.
    orders["order_value"] = pd.to_numeric(orders["order_value"], errors="coerce")
    orders["discount"] = pd.to_numeric(orders["discount"], errors="coerce")
    orders["delivery_fee"] = pd.to_numeric(orders["delivery_fee"], errors="coerce")

    # Net revenue is counted only for delivered orders.
    orders["net_revenue"] = 0.0
    delivered_mask = orders["order_status"] == "Delivered"
    orders.loc[delivered_mask, "net_revenue"] = (
        orders.loc[delivered_mask, "order_value"]
        - orders.loc[delivered_mask, "discount"]
        + orders.loc[delivered_mask, "delivery_fee"]
    )
    orders["net_revenue"] = orders["net_revenue"].round(2)

    # Add useful fields for analysis. The original four CSVs remain unchanged.
    analysis_orders = orders.merge(
        customers[["customer_id", "city"]].rename(columns={"city": "customer_city"}),
        on="customer_id", how="left"
    ).merge(
        restaurants[["restaurant_id", "restaurant_name", "restaurant_rating"]],
        on="restaurant_id", how="left"
    )
    analysis_orders["month"] = analysis_orders["order_date"].dt.strftime("%Y-%m")
    analysis_orders["day_type"] = analysis_orders["order_date"].dt.dayofweek.map(
        lambda day: "Weekend" if day >= 5 else "Weekday"
    )

    analysis_orders.to_csv(DATA_FOLDER / "cleaned_orders.csv", index=False)

    # 4. Basic exploratory data analysis printed in the terminal.
    print("\n--- QUICKBITE SUMMARY ---")
    print(f"Total orders: {len(analysis_orders):,}")
    print(f"Delivered orders: {delivered_mask.sum():,}")
    print(f"Net revenue: INR {analysis_orders['net_revenue'].sum():,.2f}")
    print(f"Average order value: INR {analysis_orders['order_value'].mean():,.2f}")
    print("\nOrders by city:")
    print(analysis_orders["customer_city"].value_counts())
    print("\nRevenue by food category:")
    print(analysis_orders.groupby("food_category")["net_revenue"].sum().sort_values(ascending=False).round(2))

    # 5. Create charts for the project.
    monthly_revenue = analysis_orders.groupby("month", as_index=False)["net_revenue"].sum()
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=monthly_revenue, x="month", y="net_revenue", marker="o", color="#e76f51")
    plt.title("Monthly Net Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Net revenue (INR)")
    plt.xticks(rotation=45)
    save_chart("01_monthly_revenue.png")

    city_orders = analysis_orders["customer_city"].value_counts().reset_index()
    city_orders.columns = ["city", "orders"]
    plt.figure(figsize=(9, 5))
    sns.barplot(data=city_orders, x="orders", y="city", hue="city", legend=False)
    plt.title("Orders by City")
    plt.xlabel("Number of orders")
    plt.ylabel("City")
    save_chart("02_orders_by_city.png")

    category_revenue = analysis_orders.groupby("food_category", as_index=False)["net_revenue"].sum()
    category_revenue = category_revenue.sort_values("net_revenue", ascending=False)
    plt.figure(figsize=(9, 5))
    sns.barplot(data=category_revenue, x="net_revenue", y="food_category", hue="food_category", legend=False)
    plt.title("Revenue by Food Category")
    plt.xlabel("Net revenue (INR)")
    plt.ylabel("Food category")
    save_chart("03_revenue_by_food_category.png")

    top_restaurants = analysis_orders.groupby("restaurant_name", as_index=False)["net_revenue"].sum()
    top_restaurants = top_restaurants.nlargest(10, "net_revenue").sort_values("net_revenue")
    plt.figure(figsize=(10, 6))
    sns.barplot(data=top_restaurants, x="net_revenue", y="restaurant_name", hue="restaurant_name", legend=False)
    plt.title("Top 10 Restaurants by Net Revenue")
    plt.xlabel("Net revenue (INR)")
    plt.ylabel("Restaurant")
    save_chart("04_top_restaurants.png")

    plt.figure(figsize=(6, 5))
    sns.countplot(data=analysis_orders, x="order_status", hue="order_status", legend=False)
    plt.title("Delivered vs Cancelled Orders")
    plt.xlabel("Order status")
    plt.ylabel("Number of orders")
    save_chart("05_order_status.png")

    payment_counts = analysis_orders["payment_method"].value_counts().reset_index()
    payment_counts.columns = ["payment_method", "orders"]
    plt.figure(figsize=(7, 5))
    sns.barplot(data=payment_counts, x="orders", y="payment_method", hue="payment_method", legend=False)
    plt.title("Payment Method Distribution")
    plt.xlabel("Number of orders")
    plt.ylabel("Payment method")
    save_chart("06_payment_methods.png")

    print(f"\nCleaned file saved: {DATA_FOLDER / 'cleaned_orders.csv'}")
    print(f"Charts saved in: {OUTPUT_FOLDER}")


if __name__ == "__main__":
    main()
