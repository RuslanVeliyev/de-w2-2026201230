import pandas as pd

ID = "2026201230"
pd.set_option("display.width", 250)
pd.set_option("display.max_columns", 30)

df = pd.read_csv(f"cleaned_{ID}.csv", parse_dates=["order_date"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

# 4(a) şəhər x ay gəlir pivotu (yalnız completed)
done = df[df["status"] == "completed"]
raw = done.pivot_table(index="city", columns="month", values="amount", aggfunc="sum")
pivot = raw.round(2)
print("--- 4(a) şəhər x ay gəliri (completed)")
print(pivot)
print("pivot cəmi:", round(raw.sum().sum(), 2),
      "| completed amount cəmi:", round(done["amount"].sum(), 2))
pivot.to_csv("pivot_city_month.csv")

# 4(b) müştərinin 1-ci və 2-ci sifarişi arasındakı günlərin medianı
def gap_median(d):
    d = d.sort_values(["customer_id", "order_date", "order_id"]).copy()
    d["rank"] = d.groupby("customer_id").cumcount()
    first = d[d["rank"] == 0].set_index("customer_id")["order_date"]
    second = d[d["rank"] == 1].set_index("customer_id")["order_date"]
    gaps = (second - first.reindex(second.index)).dt.days
    return gaps.median(), len(gaps)

print("--- 4(b) 1-ci və 2-ci sifariş arası günlərin medianı")
med, n = gap_median(df)
print("bütün sifarişlər:", med, "gün,", n, "müştəri")
med, n = gap_median(done)
print("yalnız completed:", med, "gün,", n, "müştəri")

# 4(c) gəlirin ən çox olduğu ay və şəhər
stack = pivot.stack()
print("--- 4(c)")
print("ən çox gəlirli (şəhər, ay):", stack.idxmax(), round(stack.max(), 2))
print("aylar üzrə (ilk 3):")
print(pivot.sum().sort_values(ascending=False).head(3))
print("şəhərlər üzrə:")
print(pivot.sum(axis=1).sort_values(ascending=False))
