import random

countries = ["Uzbekistan", "USA", "Germany", "South Korea", "UAE"]
categories = ["Electronics", "Clothing", "HomeAppliances", "Books", "SoftwareSaaS"]

with open("ecommerce_orders.txt", "w", encoding="utf-8") as f:
    for i in range(1, 100001):
        order_id = f"ORD-{i:06d}"
        category = random.choice(categories)
        country = random.choice(countries)
        price_usd = round(random.uniform(10.0, 1200.0), 2)
        f.write(f"{order_id} | {category} | {country} | {price_usd}\n")

print("100 000 qatorli ecommerce_orders.txt muvaffaqiyatli yaratildi!")

with open("ecommerce_orders.txt", "r", encoding="utf-8") as f:
    for _ in range(5):
        print(f.readline().strip())