import pandas as pd 

customers = [
    {"customer_id": 1, "name": "Ana", "city": "Beograd"},
    {"customer_id": 2, "name": "Marko", "city": "Novi Sad"},
    {"customer_id": 3, "name": "Jelena", "city": "Niš"},
    {"customer_id": 4, "name": "Petar", "city": "Beograd"},
    {"customer_id": 5, "name": "Ivana", "city": "Kragujevac"},
]

orders = [
    {"order_id": 101, "customer_id": 1, "category": "Laptop", "price": 1000, "quantity": 1, "date": "2024-01-05"},
    {"order_id": 102, "customer_id": 2, "category": "Phone", "price": 700, "quantity": 1, "date": "2024-01-15"},
    {"order_id": 103, "customer_id": 1, "category": "Accessories", "price": 50, "quantity": 3, "date": "2024-02-01"},
    {"order_id": 104, "customer_id": 3, "category": "Laptop", "price": 1200, "quantity": 1, "date": "2024-02-10"},
    {"order_id": 105, "customer_id": 4, "category": "Accessories", "price": 40, "quantity": 2, "date": "2024-03-01"},
    {"order_id": 106, "customer_id": 5, "category": "Phone", "price": 650, "quantity": 1, "date": "2024-03-10"},
    {"order_id": 107, "customer_id": 2, "category": "Laptop", "price": 1100, "quantity": 1, "date": "2024-03-15"},
]

df_customers = pd.DataFrame(customers)
df_orders = pd.DataFrame(orders)

# spajanje df customers i df orders 

df = pd.merge(df_customers,df_orders,on = "customer_id")
print(df)

#dodavanje kolone revenue 

df['revenue'] = df['price'] * df['quantity']

#pretvaranje date u datetime

df['date'] = pd.to_datetime(df['date'])

#dodavanje kolone mesec

df['month'] = df['date'].dt.month

print(df)

#ukupan revenue 

total_revenue  = df['revenue'].sum()
print('Total revenue:',total_revenue)

#prosecna vrednost porudzbine

avg_order_value = df['revenue'].mean()
print('Average value of order:',avg_order_value)

#ukupan broj porudzbina 

total_number_of_orders = df['order_id'].count()
print('Total number of orders:',total_number_of_orders)

#ukupan broj kupaca 

total_number_of_customers = df['customer_id'].nunique()
print('Total number of customers:',total_number_of_customers)

#najbolja kategorija 

best_category = df['category']['revenue'].sum().sort_values(ascending = False).head(1)
print('Best category:',best_category)

#revenue po gradu pivot table

revenue_per_city_pivot = pd.pivot_table(
    df,
    values = 'revenue',
    index = 'city',
    columns = 'category',
    aggfunc="sum",
    fill_value=0
)

print(revenue_per_city_pivot)

#vizualizacija barchart revenue po kategoriji 

revenue_per_category = df.groupby('category')['revenue'].sum().reset_index()
print('Revenue per category:',revenue_per_category)

import matplotlib.pyplot as plt
import seaborn as sns 

plt.figure(figsize =(10,6))
sns.barplot(data = revenue_per_category,x = 'revenue', y = 'category',color = 'red')
plt.title('Revenue per category')
plt.xlabel('Revenue')
plt.ylabel('Category')
plt.show()

#revenue po mesecima 

revenue_per_month = df.groupby('month')['revenue'].sum().reset_index()
print('Revenue per month:',revenue_per_month)

plt.figure(figsize=(10,6))
plt.plot(revenue_per_month['month'],revenue_per_month['revenue'],color = 'blue')
plt.title('Revenue per month')
plt.xlabel('Month')
plt.ylabel('Revenue')
plt.show()

#heatmap pivot table

sns.heatmap(revenue_per_city_pivot,annot = True,fmt = ".2f",cmap='Blues')
plt.title('Revenue per city and category:')
plt.show()