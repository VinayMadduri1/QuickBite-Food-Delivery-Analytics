"""Generate fictional QuickBite food-delivery CSV data.

Run from the project root:
    python python/generate_dataset.py

The script creates 15,000 orders and three related master tables in ../data.
It uses only pandas and numpy, so it is easy to run for a beginner project.
"""

from pathlib import Path
import numpy as np
import pandas as pd


# A fixed seed means everyone who runs the project gets the same dataset.
RNG = np.random.default_rng(42)
PROJECT_FOLDER = Path(__file__).resolve().parents[1]
DATA_FOLDER = PROJECT_FOLDER / "data"

CITIES = [
    "Hyderabad", "Bangalore", "Chennai", "Mumbai",
    "Delhi", "Pune", "Vijayawada", "Visakhapatnam",
]
CITY_WEIGHTS = [0.18, 0.17, 0.13, 0.16, 0.15, 0.10, 0.05, 0.06]


def random_dates(start_date, end_date, size):
    """Return random calendar dates between two dates (inclusive)."""
    start = pd.Timestamp(start_date).value // 10**9
    end = pd.Timestamp(end_date).value // 10**9
    return pd.to_datetime(RNG.integers(start, end + 1, size=size), unit="s").normalize()


def create_customers(number_of_customers=4000):
    customers = pd.DataFrame({
        "customer_id": [f"C{number:05d}" for number in range(1, number_of_customers + 1)],
        "age": RNG.integers(18, 61, size=number_of_customers),
        "gender": RNG.choice(["Male", "Female", "Other"], size=number_of_customers,
                             p=[0.50, 0.48, 0.02]),
        "city": RNG.choice(CITIES, size=number_of_customers, p=CITY_WEIGHTS),
        "signup_date": random_dates("2022-01-01", "2024-12-31", number_of_customers),
    })
    return customers


def create_restaurants():
    restaurant_templates = [
        ("Biryani House", "Biryani"), ("Spice Kitchen", "North Indian"),
        ("Dosa Corner", "South Indian"), ("Pizza Hub", "Italian"),
        ("Wok Express", "Chinese"), ("Cafe Delight", "Cafe"),
    ]
    rows = []
    restaurant_number = 1
    for city in CITIES:
        for name, cuisine in restaurant_templates:
            rows.append({
                "restaurant_id": f"R{restaurant_number:03d}",
                "restaurant_name": f"{city} {name}",
                "city": city,
                "cuisine": cuisine,
                "restaurant_rating": round(float(np.clip(RNG.normal(4.1, 0.35), 3.0, 4.9)), 1),
            })
            restaurant_number += 1
    return pd.DataFrame(rows)


def create_delivery_partners(number_of_partners=600):
    return pd.DataFrame({
        "delivery_partner_id": [f"DP{number:04d}" for number in range(1, number_of_partners + 1)],
        "partner_rating": np.round(np.clip(RNG.normal(4.2, 0.35, number_of_partners), 3.0, 5.0), 1),
        "vehicle_type": RNG.choice(["Bike", "Scooter", "Bicycle"], size=number_of_partners,
                                   p=[0.62, 0.30, 0.08]),
    })


def create_orders(customers, restaurants, partners, number_of_orders=15000):
    # Customers are sampled with a simple popularity effect: some order more often.
    customer_weights = RNG.dirichlet(np.ones(len(customers)) * 2)
    selected_customers = customers.iloc[
        RNG.choice(len(customers), size=number_of_orders, p=customer_weights)
    ].reset_index(drop=True)

    order_dates = random_dates("2024-01-01", "2025-12-31", number_of_orders)
    status = RNG.choice(["Delivered", "Cancelled"], size=number_of_orders, p=[0.92, 0.08])
    order_values = np.round(np.clip(RNG.gamma(4.0, 115.0, number_of_orders), 120, 1800), 2)
    discounts = np.round(np.minimum(order_values * 0.30, RNG.choice(
        [0, 25, 50, 75, 100, 150], size=number_of_orders,
        p=[0.28, 0.16, 0.24, 0.12, 0.14, 0.06]
    )), 2)

    order_rows = []
    for index in range(number_of_orders):
        city = selected_customers.at[index, "city"]
        city_restaurants = restaurants[restaurants["city"] == city]
        restaurant = city_restaurants.iloc[RNG.integers(0, len(city_restaurants))]
        partner = partners.iloc[RNG.integers(0, len(partners))]
        delivered = status[index] == "Delivered"
        base_delivery_time = {"Mumbai": 38, "Bangalore": 36, "Delhi": 35}.get(city, 31)
        delivery_time = round(float(np.clip(RNG.normal(base_delivery_time, 9), 15, 75))) if delivered else np.nan
        customer_rating = round(float(np.clip(RNG.normal(4.15, 0.55), 1, 5)), 1) if delivered else np.nan

        order_rows.append({
            "order_id": f"O{index + 1:06d}",
            "customer_id": selected_customers.at[index, "customer_id"],
            "restaurant_id": restaurant["restaurant_id"],
            "delivery_partner_id": partner["delivery_partner_id"],
            "order_date": order_dates[index],
            "order_value": order_values[index],
            "discount": discounts[index],
            "delivery_fee": 0 if order_values[index] >= 499 else int(RNG.choice([20, 30, 40])),
            "food_category": restaurant["cuisine"],
            "payment_method": RNG.choice(["UPI", "Cash", "Credit Card", "Debit Card", "Wallet"],
                                         p=[0.43, 0.18, 0.17, 0.12, 0.10]),
            "order_status": status[index],
            "delivery_time_minutes": delivery_time,
            "customer_rating": customer_rating,
        })
    return pd.DataFrame(order_rows)


def main():
    DATA_FOLDER.mkdir(exist_ok=True)
    customers = create_customers()
    restaurants = create_restaurants()
    partners = create_delivery_partners()
    orders = create_orders(customers, restaurants, partners)

    customers.to_csv(DATA_FOLDER / "customers.csv", index=False)
    restaurants.to_csv(DATA_FOLDER / "restaurants.csv", index=False)
    partners.to_csv(DATA_FOLDER / "delivery_partners.csv", index=False)
    orders.to_csv(DATA_FOLDER / "orders.csv", index=False)

    print("QuickBite dataset created successfully.")
    print(f"Customers: {len(customers):,}")
    print(f"Restaurants: {len(restaurants):,}")
    print(f"Delivery partners: {len(partners):,}")
    print(f"Orders: {len(orders):,}")
    print(f"Saved to: {DATA_FOLDER}")


if __name__ == "__main__":
    main()
