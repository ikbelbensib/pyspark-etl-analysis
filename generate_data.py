import pandas as pd
import random
from datetime import datetime, timedelta

random.seed(42)

products = [
    ("Laptop Pro", "Electronics", 1200),
    ("Wireless Mouse", "Electronics", 25),
    ("Mechanical Keyboard", "Electronics", 150),
    ("Monitor 4K", "Electronics", 800),
    ("Webcam HD", "Electronics", 90),
    ("USB Hub", "Electronics", 40),
    ("Headphones", "Electronics", 200),
    ("Office Chair", "Furniture", 350),
    ("Standing Desk", "Furniture", 600),
    ("Desk Lamp", "Furniture", 45),
    ("Ergonomic Chair", "Furniture", 420),
    ("Bookshelf", "Furniture", 180),
]

countries = ["France", "Germany", "Spain", "Italy", "Belgium", "Netherlands"]
statuses = ["completed", "pending", "cancelled"]
status_weights = [0.75, 0.15, 0.10]

rows = []
start_date = datetime(2023, 1, 1)

for i in range(1, 100001):
    product, category, base_price = random.choice(products)
    price = round(base_price * random.uniform(0.9, 1.1), 2)
    rows.append({
        "order_id": i,
        "customer_id": f"C{random.randint(1, 5000):04d}",
        "product": product,
        "category": category,
        "quantity": random.randint(1, 10),
        "unit_price": price,
        "country": random.choice(countries),
        "order_date": (start_date + timedelta(days=random.randint(0, 730))).strftime("%Y-%m-%d"),
        "status": random.choices(statuses, weights=status_weights)[0]
    })

df = pd.DataFrame(rows)
df.to_csv("data/sales_data_100k.csv", index=False)
print(f"Généré : {len(df)} lignes → data/sales_data_100k.csv")