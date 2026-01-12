import pandas as pd
import random
from faker import Faker
from datetime import timedelta
import numpy as np

fake = Faker()

# Columns
columns = [
    "OrderID", "OrderDate", "CustomerID", "CustomerName", "CustomerEmail", "CustomerPhone",
    "Age", "Gender", "CustomerSegment",
    "ProductID", "ProductName", "Category", "SubCategory", "Quantity", "PricePerUnit",
    "CostPerUnit", "TotalPrice", "Profit",
    "PaymentMethod", "OrderStatus", "ShippingAddress", "City", "Country", "ZipCode",
    "OrderMonth", "DeliveryDate", "TopSellingFlag"
]

products = [
    ("Casual Shirt", "Fashion", "Shirts"),
    ("Formal Pants", "Fashion", "Pants"),
    ("Running Shoes", "Fashion", "Shoes"),
    ("Leather Jacket", "Fashion", "Jackets"),
    ("Sunglasses", "Fashion", "Glasses"),
    ("Smartphone", "Electronics", "Mobile"),
    ("Laptop", "Electronics", "Computers"),
    ("Coffee Maker", "Home & Kitchen", "Appliances"),
    ("Novel Book", "Books", "Fiction"),
    ("Yoga Mat", "Sports", "Fitness"),
    ("Lipstick", "Beauty", "Cosmetics"),
]

payment_methods = ["Credit Card", "Debit Card", "PayPal", "Cash on Delivery", "Wallet"]
order_statuses = ["Pending", "Shipped", "Delivered", "Cancelled"]
genders = ["Male", "Female"]

locations = [
    ("Lahore", "Pakistan"),
    ("Rawalpindi", "Pakistan"),
    ("Islamabad", "Pakistan"),
    ("Sargodha", "Pakistan"),
    ("Karachi", "Pakistan"),
    ("Multan", "Pakistan"),
    ("Faisalabad", "Pakistan")
]

def segment_by_age(age):
    if age <= 12:
        return "Kids"
    elif age <= 19:
        return "Teens"
    elif age <= 35:
        return "Young Adults"
    elif age <= 60:
        return "Adults"
    else:
        return "Seniors"

def pakistan_phone():
    prefix = random.choice(["030", "031", "032", "033", "034", "035", "036", "037", "038", "039"])
    return f"+92{prefix[1:]}{random.randint(1000000, 9999999)}"

# Generate data
data = []
for i in range(1, 5001):
    order_id = f"ORD{i:05d}"
    order_date = fake.date_between(start_date='-5M', end_date='today')
    customer_id = f"CUST{random.randint(1000, 5000)}"
    customer_name = fake.name()
    customer_email = fake.email()
    customer_phone = pakistan_phone()
    age = random.randint(5, 70)
    gender = random.choice(genders)
    customer_segment = segment_by_age(age)

    product_name, category, subcategory = random.choice(products)
    product_id = f"PROD{random.randint(100, 999)}"
    quantity = random.randint(1, 5)
    price_per_unit = random.randint(300, 2000)
    cost_per_unit = int(price_per_unit * random.uniform(0.5, 0.8))
    total_price = price_per_unit * quantity
    profit = (price_per_unit - cost_per_unit) * quantity

    payment_method = random.choice(payment_methods)
    order_status = random.choice(order_statuses)

    shipping_address = fake.street_address()
    city, country = random.choice(locations)
    zipcode = fake.zipcode()

    order_month = order_date.month

    # ✅ Modified DeliveryDate logic
    if order_status in ["Pending", "Cancelled"]:
        delivery_date = pd.NaT  # leave blank
    else:
        delivery_date = order_date + timedelta(days=random.randint(2, 10))

    top_selling_product = product_name in ["Casual Shirt", "Running Shoes", "Smartphone"]

    data.append([
        order_id, order_date, customer_id, customer_name, customer_email, customer_phone,
        age, gender, customer_segment,
        product_id, product_name, category, subcategory, quantity, price_per_unit,
        cost_per_unit, total_price, profit,
        payment_method, order_status, shipping_address, city, country, zipcode,
        order_month, delivery_date, top_selling_product
    ])

df = pd.DataFrame(data, columns=columns)

# 🔴 Introduce 200–300 missing values randomly in other columns
num_missing = random.randint(200, 300)
for _ in range(num_missing):
    row = random.randint(0, len(df) - 1)
    col = random.choice(df.columns)
    # skip DeliveryDate so that Pending/Cancelled logic is not broken
    if col != "DeliveryDate":
        df.loc[row, col] = np.nan

# Save CSV
df.to_csv("DD_missing.csv", index=False)
print(f"CSV generated with {num_missing} random missing values (Pending/Cancelled DeliveryDate is preserved)!")
