"""
generate_data.py
-----------------
Creates a synthetic but realistic e-commerce sales dataset.
This simulates ~2 years of order data for an online electronics/lifestyle store.

Run: python scripts/generate_data.py
Output: data/sales_data.csv
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

np.random.seed(42)

# ---- Reference data ----------------------------------------------------
products = [
    ("P001", "Wireless Mouse", "Electronics", 599),
    ("P002", "Bluetooth Headphones", "Electronics", 1499),
    ("P003", "Laptop Stand", "Accessories", 899),
    ("P004", "Mechanical Keyboard", "Electronics", 2799),
    ("P005", "USB-C Hub", "Accessories", 1199),
    ("P006", "Smart Watch", "Electronics", 3999),
    ("P007", "Yoga Mat", "Fitness", 799),
    ("P008", "Water Bottle", "Fitness", 349),
    ("P009", "Desk Lamp", "Home", 999),
    ("P010", "Office Chair", "Home", 6999),
    ("P011", "Notebook Set", "Stationery", 249),
    ("P012", "Backpack", "Accessories", 1799),
]

regions = ["North", "South", "East", "West"]
payment_methods = ["UPI", "Credit Card", "Debit Card", "Net Banking", "COD"]

n_orders = 5000
start_date = datetime(2024, 1, 1)
end_date = datetime(2025, 12, 31)
date_range_days = (end_date - start_date).days

rows = []
for i in range(1, n_orders + 1):
    order_id = f"ORD{i:05d}"
    order_date = start_date + timedelta(days=int(np.random.randint(0, date_range_days)))
    customer_id = f"CUST{np.random.randint(1, 900):04d}"

    prod = products[np.random.randint(0, len(products))]
    product_id, product_name, category, base_price = prod

    quantity = np.random.choice([1, 1, 1, 2, 2, 3], p=[0.45, 0.2, 0.15, 0.1, 0.06, 0.04])
    # small random price fluctuation to mimic discounts
    price = round(base_price * np.random.uniform(0.85, 1.05), 2)

    region = np.random.choice(regions, p=[0.3, 0.25, 0.25, 0.2])
    payment = np.random.choice(payment_methods, p=[0.35, 0.25, 0.2, 0.1, 0.1])

    rows.append([
        order_id, order_date.strftime("%Y-%m-%d"), customer_id,
        product_id, product_name, category, quantity, price,
        region, payment
    ])

df = pd.DataFrame(rows, columns=[
    "order_id", "order_date", "customer_id", "product_id", "product_name",
    "category", "quantity", "unit_price", "region", "payment_method"
])
df["revenue"] = (df["quantity"] * df["unit_price"]).round(2)

df.to_csv("data/sales_data.csv", index=False)
print(f"Generated {len(df)} rows -> data/sales_data.csv")
print(df.head())
