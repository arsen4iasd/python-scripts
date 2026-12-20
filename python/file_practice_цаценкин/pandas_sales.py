import pandas as pd


df = pd.read_csv('data/sales.csv')


df['total'] = df['quantity'] * df['price']


revenue_by_product = df.groupby('product')['total'].sum().sort_values(ascending=False)
print("Выручка по товарам:")
print(revenue_by_product)


big_sales = revenue_by_product[revenue_by_product > 500]
print("\nТовары с выручкой > 500:")
print(big_sales)


receipt_sums = df.groupby('receipt')['total'].sum()
average_receipt = receipt_sums.mean()
print("\nСредний чек:", round(average_receipt, 2), "руб.")


revenue_by_product.to_csv('data/pandas_report.csv', header=['Total_Revenue'])
print("\nОтчет сохранен в pandas_report.csv")