import pandas as pd

ID = "2026201230"
orders = pd.read_csv(f"orders_{ID}.csv")
customers = pd.read_json(f"customers_{ID}.jsonl", lines=True)

log = []

def log_step(step, before, after, reason):
    log.append({
        "addım": step,
        "əvvəl_sətir": before,
        "sonra_sətir": after,
        "təsir_edən_sətir": before - after,
        "səbəb": reason,
    })

# Addım 1: tam dublikat sətirlər
before = len(orders)
orders = orders.drop_duplicates()
log_step("orders: dublikatlar silindi", before, len(orders),
         "Tam eyni sətirlər eyni sifarişin təkrarıdır")

before = len(customers)
customers = customers.drop_duplicates()
log_step("customers: dublikatlar silindi", before, len(customers),
         "Eyni müştəri bir neçə dəfə yazılıb, birləşdirmədə sətir artımına səbəb olar")

pd.DataFrame(log).to_csv("cleaning_log.csv", index=False)
print(pd.DataFrame(log).to_string())
