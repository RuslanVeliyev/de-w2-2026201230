import pandas as pd

orders = pd.read_csv("orders_2026201230.csv")
customers = pd.read_json("customers_2026201230.jsonl", lines=True)

print("--- status value_counts")
print(orders["status"].value_counts())

print("--- city value_counts")
print(customers["city"].value_counts())

print("--- duplicates")
print("orders: tam dublikat sətir:", orders.duplicated().sum())
print("orders: order_id təkrarı:", orders["order_id"].duplicated().sum())
print("customers: tam dublikat sətir:", customers.duplicated().sum())
print("customers: customer_id təkrarı:", customers["customer_id"].duplicated().sum())

print("--- amount")
print(orders["amount"].describe())
print("mənfi və ya sıfır məbləğ:", (orders["amount"] <= 0).sum())

print("--- tarix")
dates = pd.to_datetime(orders["order_date"], format="%d.%m.%Y", errors="coerce")
print("oxunmayan tarix:", dates.isna().sum())
print("min:", dates.min(), "max:", dates.max())
print("2026-12-14-dən sonrakı:", (dates > "2026-12-14").sum())
