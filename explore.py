import pandas as pd

orders = pd.read_csv("orders_2026201230.csv")
customers = pd.read_json("customers_2026201230.jsonl", lines=True)

for name, df in [("orders", orders), ("customers", customers)]:
    print("=" * 40, name)
    print("shape:", df.shape)
    df.info()
    print(df.isna().sum())
    print(df.sample(15, random_state=1))
