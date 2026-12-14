import pandas as pd

ID = "2026201230"
orders = pd.read_csv(f"orders_{ID}.csv").drop_duplicates()
orders["status"] = orders["status"].str.strip().str.lower()
orders["date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")

print("ən böyük gün nömrəsi (hamısı):", orders["date"].dt.day.max())
y27 = orders[orders["date"].dt.year == 2027]
print("2027 sətirləri:", len(y27))
print(y27["status"].value_counts())
print("gün aralığı:", y27["date"].dt.day.min(), "-", y27["date"].dt.day.max())
print("boş amount:", y27["amount"].isna().sum(),
      "| mənfi:", (y27["amount"] < 0).sum(),
      "| >1000:", (y27["amount"] > 1000).sum())
print("2026 mart ayı sətir sayı (müqayisə):",
      ((orders["date"].dt.year == 2026) & (orders["date"].dt.month == 3)).sum())
