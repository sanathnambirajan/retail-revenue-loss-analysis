import sqlite3
import pandas as pd

conn = sqlite3.connect("data/processed/retail.db")

sales = pd.read_sql("SELECT * FROM sales WHERE ABS(Quantity) < 50000", conn)
with open("sql/08_customer_status.sql") as f:
    customers = pd.read_sql(f.read(), conn)
conn.close()

names = sales.groupby("StockCode")["Description"].max()
sales["Product"] = sales["StockCode"].map(names)
sales["Month"] = pd.to_datetime(sales["Month"] + "-01")
sales["Sales"] = sales["Revenue"].where(sales["Cancelled"] == 0, 0)
sales["CancelledValue"] = -sales["Revenue"].where(sales["Cancelled"] == 1, 0)

summary = sales.groupby(["Month", "Country", "StockCode", "Product"])[["Sales", "CancelledValue"]].sum().round(2).reset_index()
customers["last_order"] = pd.to_datetime(customers["last_order"])

with pd.ExcelWriter("dashboard/dashboard_data.xlsx") as writer:
    summary.to_excel(writer, sheet_name="Sales", index=False)
    customers.to_excel(writer, sheet_name="Customers", index=False)

print("Sales rows:", len(summary))
print("Customers:", len(customers))
print("Total sales:", round(summary["Sales"].sum()))
print("Total cancelled:", round(summary["CancelledValue"].sum()))
