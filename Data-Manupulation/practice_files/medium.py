import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("ecom.csv")

monthly_sales = df.groupby('OrderMonth')['TotalPrice'].sum()
#print(monthly_sales)

profit_by_category = df.groupby('Category')['Profit'].sum()
#print(profit_by_category)

#Identify customers who spent the most.
top_customers = df.groupby('CustomerID')['TotalPrice'].sum().sort_values(ascending=False).head(10)
#print(top_customers)

top_products = df.groupby('ProductName')['Quantity'].sum().sort_values(ascending=False).head(5)
#print(top_products)

monthly_sales = df.groupby('OrderMonth')['TotalPrice'].sum()

# Plot monthly sales
plt.figure(figsize=(8,5))
plt.bar(monthly_sales.index, monthly_sales.values, color='skyblue')
plt.title("Total Sales per Month")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(monthly_sales.index)
plt.show()

