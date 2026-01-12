import pandas as pd
import os

CSV_FILE = "day1.csv"
if not os.path.exists(CSV_FILE):
    raise FileNotFoundError(f"{CSV_FILE} not found!")

df = pd.read_csv(CSV_FILE, parse_dates=["OrderDate", "DeliveryDate"])

df["TotalPrice"] = df["PricePerUnit"] * df["Quantity"]
df["Profit"] = df["TotalPrice"] - (df["CostPerUnit"] * df["Quantity"])

report = {}
report["Total_Sales"] = df["TotalPrice"].sum()
report["Total_Profit"] = df["Profit"].sum()

status_counts = df["OrderStatus"].value_counts()
report["Shipped"] = status_counts.get("Shipped", 0)
report["Cancelled"] = status_counts.get("Cancelled", 0)
report["Pending"] = status_counts.get("Pending", 0)

top_products = df.groupby("ProductName")["Quantity"].sum().sort_values(ascending=False).head(5)
city_sales = df.groupby("City")["TotalPrice"].sum().sort_values(ascending=False).head(5)

report["Top Products"] = top_products.to_dict()
report["Top Sales in City"] = city_sales.to_dict()

output_file = "automation_report_day1.xlsx"
with pd.ExcelWriter(output_file) as writer:
    pd.DataFrame(list(report.items()), columns=["Metric", "Value"]).to_excel(writer, sheet_name="Summary", index=False)
    top_products.to_frame("Quantity Sold").to_excel(writer, sheet_name="Top Products")
    city_sales.to_frame("Total Sales").to_excel(writer, sheet_name="City Sales")
