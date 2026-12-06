"""
simulate_orders.py
Generates 6,000 synthetic quick-commerce orders across 12 dark stores over 4 weeks,
plus a raw export containing realistic data quality anomalies for Excel/SQL cleaning.
"""

import os
import random
from datetime import datetime, timedelta
import numpy as np
import pandas as pd

def generate_datasets(seed: int = 42, n_orders: int = 6000) -> None:
    random.seed(seed)
    np.random.seed(seed)

    stores = [
        ("DS-DEL-01", "Delhi NCR"), ("DS-DEL-02", "Delhi NCR"),
        ("DS-DEL-03", "Delhi NCR"), ("DS-DEL-04", "Delhi NCR"),
        ("DS-HYD-01", "Hyderabad"), ("DS-HYD-02", "Hyderabad"),
        ("DS-HYD-03", "Hyderabad"), ("DS-HYD-04", "Hyderabad"),
        ("DS-PUN-01", "Pune"),      ("DS-PUN-02", "Pune"),
        ("DS-PUN-03", "Pune"),      ("DS-PUN-04", "Pune"),
    ]
    categories = [
        "Fruits & Vegetables", "Dairy & Bakery", "Snacks & Beverages",
        "Instant & Frozen Food", "Personal Care", "Household Essentials"
    ]

    start_date = datetime(2026, 10, 5)
    hour_weights = [1, 0.5, 0.3, 0.3, 0.5, 1, 2, 4, 6, 6, 5, 4, 4, 3, 3, 4, 5, 7, 9, 10, 9, 7, 4, 2]
    rows = []

    for i in range(1, n_orders + 1):
        order_id = f"BLK-{100000 + i}"
        order_date = (start_date + timedelta(days=random.randint(0, 27))).strftime("%Y-%m-%d")
        hour = random.choices(range(24), weights=hour_weights, k=1)[0]
        order_time = f"{hour:02d}:{random.randint(0, 59):02d}:{random.randint(0, 59):02d}"
        store_id, city = random.choice(stores)
        category = random.choice(categories)
        status = "Cancelled" if random.random() < 0.06 else "Delivered"
        distance_km = round(float(np.clip(np.random.normal(2.2, 0.8), 0.4, 4.8)), 2)
        promised_mins = 10 if distance_km <= 2.5 else 15

        if status == "Cancelled":
            prep_mins = rider_wait_mins = travel_mins = actual_mins = np.nan
        else:
            is_peak = (18 <= hour <= 22) or (8 <= hour <= 10)
            is_bottleneck_store = store_id in ["DS-DEL-02", "DS-HYD-03", "DS-PUN-01"]
            prep_mins = round(float(np.clip(np.random.normal(2.6 + (1.4 if is_bottleneck_store else 0.0) + (0.9 if is_peak else 0.0), 0.7), 1.0, 8.5)), 1)
            rider_wait_mins = round(float(np.clip(np.random.normal(1.5 + (1.2 if is_peak else 0.0) + (0.8 if store_id in ["DS-DEL-04", "DS-HYD-03"] else 0.0), 0.6), 0.3, 7.0)), 1)
            travel_mins = round(float(np.clip(np.random.normal(distance_km * (2.3 if is_peak else 1.8), 0.9), 1.5, 14.0)), 1)
            actual_mins = round(prep_mins + rider_wait_mins + travel_mins, 1)

        order_value = round(float(np.clip(np.random.lognormal(5.6, 0.55), 85, 2400)), 2)
        rows.append([
            order_id, order_date, order_time, store_id, city, category, status,
            promised_mins, actual_mins, distance_km, prep_mins, rider_wait_mins,
            travel_mins, order_value
        ])

    cols = [
        "order_id", "order_date", "order_time", "dark_store_id", "city",
        "product_category", "order_status", "promised_delivery_minutes",
        "actual_delivery_minutes", "distance_km", "prep_time_minutes",
        "rider_wait_minutes", "travel_time_minutes", "order_value_inr"
    ]
    df_clean = pd.DataFrame(rows, columns=cols)
    os.makedirs("data", exist_ok=True)
    df_clean.to_csv("data/cleaned_blinkit_orders.csv", index=False)

    df_raw = df_clean.copy()
    space_idx = np.random.choice(df_raw.index, size=40, replace=False)
    df_raw.loc[space_idx, "product_category"] = "  " + df_raw.loc[space_idx, "product_category"] + " "
    case_idx = np.random.choice(df_raw.index, size=25, replace=False)
    df_raw.loc[case_idx, "product_category"] = df_raw.loc[case_idx, "product_category"].str.lower()
    df_raw = pd.concat([df_raw, df_raw.sample(12, random_state=seed)], ignore_index=True)
    df_raw.to_csv("data/raw_blinkit_orders.csv", index=False)
    print(f"Generated {len(df_clean)} cleaned records and {len(df_raw)} raw records.")

if __name__ == "__main__":
    generate_datasets()
