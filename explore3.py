import pandas as pd

ID = "2026201230"
orders = pd.read_csv(f"orders_{ID}.csv").drop_duplicates()
orders["status"] = orders["status"].str.strip().str.lower()
orders["date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")

print("--- boş amount, status üzrə")
print(orders[orders["amount"].isna()]["status"].value_counts())

print("--- mənfi amount")
neg = orders[orders["amount"] < 0]
print("say:", len(neg))
print(neg["status"].value_counts())
print(neg["amount"].describe())
print("sıfır amount:", (orders["amount"] == 0).sum())

print("--- ekstrem amount")
print(orders["amount"].quantile([0.5, 0.9, 0.99, 0.999]))
print("amount > 1000:", (orders["amount"] > 1000).sum())
print(orders["amount"].nlargest(10).to_string())

print("--- gələcək tarix (2026-12-14-dən sonra), status üzrə")
future = orders[orders["date"] > "2026-12-14"]
print("say:", len(future))
print(future["status"].value_counts())
print("min tarix:", future["date"].min(), "max:", future["date"].max())
