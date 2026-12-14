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


# Addım 2: status yazılışının standartlaşdırılması
changed = (orders["status"] != orders["status"].str.strip().str.lower()).sum()
orders["status"] = orders["status"].str.strip().str.lower()
log.append({
    "addım": "orders: status kiçik hərfə çevrildi",
    "əvvəl_sətir": len(orders),
    "sonra_sətir": len(orders),
    "təsir_edən_sətir": changed,
    "səbəb": "Completed və completed eyni statusdur, ardıcıllıq pozulub",
})
print(orders["status"].value_counts())


# Addım 3: şəhər adlarının standartlaşdırılması
city_map = {
    "baku": "Bakı", "baki": "Bakı", "bakı": "Bakı",
    "ganja": "Gəncə", "gence": "Gəncə", "gəncə": "Gəncə",
    "lankaran": "Lənkəran", "lənkəran": "Lənkəran",
    "sumgait": "Sumqayıt", "sumqayıt": "Sumqayıt",
}
before_unique = customers["city"].nunique()
cleaned = customers["city"].str.strip().str.lower().map(city_map)
assert cleaned.notna().all(), "xəritədə olmayan şəhər var"
changed = (customers["city"] != cleaned).sum()
customers["city"] = cleaned
log.append({
    "addım": "customers: şəhər adları standartlaşdırıldı",
    "əvvəl_sətir": len(customers),
    "sonra_sətir": len(customers),
    "təsir_edən_sətir": changed,
    "səbəb": f"{before_unique} yazılış 4 şəhərə endirildi, pivot düzgün qruplaşsın",
})
print(customers["city"].value_counts())


# Addım 4: 15.03.2027 tarixli sətirlər
orders["order_date"] = pd.to_datetime(orders["order_date"], format="%d.%m.%Y")
before = len(orders)
orders = orders[orders["order_date"].dt.year == 2026]
log.append({
    "addım": "orders: 2027 tarixli sətirlər silindi",
    "əvvəl_sətir": before,
    "sonra_sətir": len(orders),
    "təsir_edən_sətir": before - len(orders),
    "səbəb": "Bütün 137 sətir eyni gündədir (15.03.2027), data 2026-dır, düzəltmək üçün əsas yoxdur",
})


# Addım 5: mənfi məbləğlər
neg = orders["amount"] < 0
changed = neg.sum()
orders.loc[neg, "amount"] = orders.loc[neg, "amount"].abs()
log.append({
    "addım": "orders: mənfi məbləğlər abs() ilə düzəldildi",
    "əvvəl_sətir": len(orders),
    "sonra_sətir": len(orders),
    "təsir_edən_sətir": changed,
    "səbəb": "Mənfilərin mütləq qiyməti normal məbləğlərlə eyni paylanmadadır (median 31.08 və 33.03), işarə səhvi ehtimalı yüksəkdir",
})
print("mənfi qalıb:", (orders["amount"] < 0).sum(), "| min amount:", orders["amount"].min())


# Addım 6: ekstrem məbləğlər (1000-ə vurulma səhvi)
big = orders["amount"] > 1000
fix = big & (orders["amount"] % 1 == 0)
print("1000-dən böyük:", big.sum(), "| onlardan tam ədəd:", fix.sum())
orders.loc[fix, "amount"] = orders.loc[fix, "amount"] / 1000
log.append({
    "addım": "orders: ekstrem məbləğlər 1000-ə bölündü",
    "əvvəl_sətir": len(orders),
    "sonra_sətir": len(orders),
    "təsir_edən_sətir": fix.sum(),
    "səbəb": "1000-dən böyük dəyərlərin demək olar ki, hamısı tam ədəddir (normal məbləğlərdə 0.95%), 1000-ə bölünəndə normal aralığa düşür",
})
print("qalan 1000-dən böyük:", (orders["amount"] > 1000).sum(), "| max:", orders["amount"].max())


# Addım 7: boş məbləğlər (saxlanılır)
missing = orders["amount"].isna().sum()
print("boş amount (saxlanılır):", missing)
log.append({
    "addım": "orders: boş məbləğlər saxlanıldı",
    "əvvəl_sətir": len(orders),
    "sonra_sətir": len(orders),
    "təsir_edən_sətir": missing,
    "səbəb": "Sifarişlər həqiqidir, tarixləri 4(b) üçün lazımdır; doldurmaq uydurma rəqəm əlavə edər; pivotda boş dəyər cəmə daxil olmur",
})


# Addım 8: telefon formatının standartlaşdırılması
def norm_phone(p):
    digits = "".join(ch for ch in p if ch.isdigit())
    if len(digits) == 12 and digits.startswith("994"):
        digits = digits[3:]
    elif len(digits) == 10 and digits.startswith("0"):
        digits = digits[1:]
    return digits

national = customers["phone"].map(norm_phone)
assert (national.str.len() == 9).all(), "9 rəqəmli olmayan nömrə var"
new_phone = "+994 " + national.str[:2] + " " + national.str[2:]
changed = (customers["phone"] != new_phone).sum()
customers["phone"] = new_phone
log.append({
    "addım": "customers: telefon formatı standartlaşdırıldı",
    "əvvəl_sətir": len(customers),
    "sonra_sətir": len(customers),
    "təsir_edən_sətir": changed,
    "səbəb": "3 fərqli yazılış (+994 50 ..., (055) ..., 050-...) vahid +994 XX XXXXXXX formatına gətirildi, ardıcıllıq üçün",
})
print(customers["phone"].head(8).to_string())


# Addım 9: boş email-lər (saxlanılır)
missing_email = customers["email"].isna().sum()
print("boş email (saxlanılır):", missing_email)
log.append({
    "addım": "customers: boş email-lər saxlanıldı",
    "əvvəl_sətir": len(customers),
    "sonra_sətir": len(customers),
    "təsir_edən_sətir": missing_email,
    "səbəb": "Email analitik cədvəllərdə istifadə olunmur; müştərini silmək onun sifarişlərini birləşdirmədə itirərdi",
})


# Addım 10: sifarişlərin müştərilərlə birləşdirilməsi
merged = orders.merge(customers, on="customer_id", how="left",
                      validate="m:1", indicator=True)
orphan_mask = merged["_merge"] == "left_only"
print(merged["_merge"].value_counts())
print("müştərisi tapılmayan unikal customer_id:",
      merged.loc[orphan_mask, "customer_id"].nunique())
print("sifarişi olmayan müştəri:",
      (~customers["customer_id"].isin(orders["customer_id"])).sum())
log.append({
    "addım": "orders + customers: left join (validate=m:1, indicator=True)",
    "əvvəl_sətir": len(orders),
    "sonra_sətir": len(merged),
    "təsir_edən_sətir": orphan_mask.sum(),
    "səbəb": "Müştərisi tapılmayan sifarişlər sayıldı (təsir_edən_sətir); left join sifarişləri itirmir, qərar növbəti addımda",
})


# Addım 11: müştərisi tapılmayan sifarişlər (şəhər = Naməlum)
merged["city"] = merged["city"].fillna("Naməlum")
log.append({
    "addım": "orders: müştərisi tapılmayan sifarişlərin şəhəri Naməlum edildi",
    "əvvəl_sətir": len(merged),
    "sonra_sətir": len(merged),
    "təsir_edən_sətir": orphan_mask.sum(),
    "səbəb": "30 customer_id (2231-2260) müştəri cədvəlində yoxdur; sifarişlər həqiqidir, silmək gəliri və 4(b) hesabını pozardı",
})
print(merged["city"].value_counts())

pd.DataFrame(log).to_csv("cleaning_log.csv", index=False)
print(pd.DataFrame(log).to_string())

# Təmizlənmiş cədvəli analiz üçün saxla (.gitignore-dadır, git-ə getmir)
merged.drop(columns="_merge").to_csv(f"cleaned_{ID}.csv", index=False)
print("saxlandı:", f"cleaned_{ID}.csv", len(merged), "sətir")
