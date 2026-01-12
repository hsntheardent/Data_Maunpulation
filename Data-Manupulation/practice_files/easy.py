import pandas as pd
df = pd.read_csv("ecom.csv")

#print(df.head()) # first 5  rows auto slect
#print(df.head(3)) # first 3 rows
#print(df.info()) # chk columns names and data types
#print(df.describe()) # Quick statistics for numeric columns
total_sales = df['TotalPrice'].sum()
print("Total Sales:",total_sales)

total_profit = df["Profit"].sum()
print("Total-Profit:", total_profit)

total_orders = df["OrderID"].nunique() #"nunique": ignores duplicates values
print("Total Orders:",total_orders)

order_status_counts = df['OrderStatus'].value_counts()
print("OrderStauts",order_status_counts)
# top 5 products 
top_products = df.groupby('ProductName')['Quantity'].sum().sort_values(ascending=False)
print(top_products.head())
# top 5 products  by Age
top_products = df.groupby(['Age', 'ProductName'])['Quantity'].sum().sort_values(ascending=False)
print(top_products.head())
# Orders by city
orders_by_city = df['City'].value_counts()
print(orders_by_city)