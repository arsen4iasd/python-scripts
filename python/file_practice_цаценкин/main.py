import json
import csv
import os

if not os.path.exists('data'):
    os.makedirs('data')


my_profile = {
    "name": "Иван",
    "age": 20,
    "city": "Москва",
    "hobbies": ["Программирование", "Чтение", "Спорт"],
    "is_employed": False
}
with open('data/profile.json', 'w', encoding='utf-8') as f:
    json.dump(my_profile, f, ensure_ascii=False, indent=2)

with open('data/profile.json', 'r', encoding='utf-8') as f:
    profile = json.load(f)
profile["updated"] = True
with open('data/profile.json', 'w', encoding='utf-8') as f:
    json.dump(profile, f, ensure_ascii=False, indent=2)


products = [
    {'name': 'Ноутбук', 'price': 45000, 'quantity': 3, 'category': 'Электроника'},
    {'name': 'Мышь', 'price': 1500, 'quantity': 10, 'category': 'Электроника'},
    {'name': 'Кофе', 'price': 150, 'quantity': 50, 'category': 'Напитки'},
    {'name': 'Хлеб', 'price': 60, 'quantity': 100, 'category': 'Выпечка'},
    {'name': 'Сыр', 'price': 350, 'quantity': 20, 'category': 'Молочное'},
]
fieldnames = ['name', 'category', 'price', 'quantity']

with open('data/products.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(products)

total_products_sum = 0
with open('data/products.csv', 'r', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        total_products_sum += float(row['price']) * int(row['quantity'])
print("Общая стоимость товаров:", total_products_sum)

sales_data = [
    ['2026-05-18', 'A001', 'Кофе', 'Напитки', 3, 150], ['2026-05-18', 'A001', 'Хлеб', 'Выпечка', 2, 60],
    ['2026-05-18', 'A002', 'Молоко', 'Молочное', 4, 45], ['2026-05-18', 'A002', 'Кофе', 'Напитки', 1, 150],
    ['2026-05-19', 'A003', 'Хлеб', 'Выпечка', 5, 60], ['2026-05-19', 'A003', 'Масло', 'Молочное', 2, 120],
    ['2026-05-19', 'A004', 'Кофе', 'Напитки', 2, 150], ['2026-05-19', 'A004', 'Сыр', 'Молочное', 1, 350],
    ['2026-05-20', 'A005', 'Молоко', 'Молочное', 3, 45], ['2026-05-20', 'A005', 'Хлеб', 'Выпечка', 1, 60],
    ['2026-05-20', 'A006', 'Сыр', 'Молочное', 2, 350], ['2026-05-20', 'A006', 'Кофе', 'Напитки', 4, 150],
    ['2026-05-21', 'A007', 'Масло', 'Молочное', 1, 120], ['2026-05-21', 'A007', 'Хлеб', 'Выпечка', 3, 60],
    ['2026-05-21', 'A008', 'Кофе', 'Напитки', 5, 150], ['2026-05-21', 'A008', 'Молоко', 'Молочное', 2, 45],
    ['2026-05-22', 'A009', 'Сыр', 'Молочное', 3, 350], ['2026-05-22', 'A009', 'Хлеб', 'Выпечка', 4, 60],
    ['2026-05-22', 'A010', 'Кофе', 'Напитки', 1, 150], ['2026-05-22', 'A010', 'Масло', 'Молочное', 2, 120],
]
with open('data/sales.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['date', 'receipt', 'product', 'category', 'quantity', 'price'])
    writer.writerows(sales_data)

revenue = {}
receipts = {}
with open('data/sales.csv', 'r', encoding='utf-8') as f:
    for row in csv.DictReader(f):
        total = int(row['quantity']) * int(row['price'])
        revenue[row['product']] = revenue.get(row['product'], 0) + total
        receipts[row['receipt']] = receipts.get(row['receipt'], 0) + total

sorted_revenue = sorted(revenue.items(), key=lambda item: item[1], reverse=True)
big_sales = [(p, t) for p, t in sorted_revenue if t > 500]
avg_receipt = sum(receipts.values()) / len(receipts)

for product, total in big_sales:
    print(product, ":", total, "руб.")
print("Средний чек:", round(avg_receipt, 2), "руб.")

final_report = {"total_revenue": sum(receipts.values()), "average_receipt": round(avg_receipt, 2)}
with open('data/final_report.json', 'w', encoding='utf-8') as f:
    json.dump(final_report, f, ensure_ascii=False, indent=2)