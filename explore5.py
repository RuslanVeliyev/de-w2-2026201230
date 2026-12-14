import pandas as pd

ID = "2026201230"
orders = pd.read_csv(f"orders_{ID}.csv").drop_duplicates()
orders["date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")
print(orders.groupby(orders["date"].dt.to_period("M")).size())
print("--- 2026-11-25 ilə 2026-12-31 arası gündəlik say")
mask = (orders["date"] >= "2026-11-25") & (orders["date"] <= "2026-12-31")
print(orders[mask].groupby("date").size().to_string())
