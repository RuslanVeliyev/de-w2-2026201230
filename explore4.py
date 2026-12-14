import pandas as pd

ID = "2026201230"
orders = pd.read_csv(f"orders_{ID}.csv").drop_duplicates()
orders["status"] = orders["status"].str.strip().str.lower()
orders["date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")
a = orders["amount"]
normal = a[(a > 0) & (a < 1000)]

print("--- mənfi məbləğlərin mütləq qiyməti")
print(a[a < 0].abs().describe())
print("--- normal məbləğlər")
print(normal.describe())

print("--- ekstrem məbləğlər (>1000)")
big = a[a > 1000]
print("say:", len(big))
print("1000-ə bölünəndə:")
print((big / 1000).describe())
print("tam ədəd olanlar (ekstremlər):", (big % 1 == 0).sum(), "/", len(big))
print("tam ədəd olanlar (normallar):", round((normal % 1 == 0).mean(), 4))

print("--- üst-üstə düşmələr")
future = orders["date"] > "2026-12-14"
print("boş amount və gələcək tarix:", (a.isna() & future).sum())
print("mənfi amount və gələcək tarix:", ((a < 0) & future).sum())
print("ekstrem amount və gələcək tarix:", ((a > 1000) & future).sum())
