import sqlite3
import pandas as pd

df = pd.read_csv("data/raw/online_retail.csv", dtype={"Invoice": str, "StockCode": str}, parse_dates=["InvoiceDate"])
print("Raw rows:", len(df))

df = df.drop_duplicates()
print("After removing duplicates:", len(df))

df = df[df["Price"] > 0]
print("After removing zero and negative prices:", len(df))

df = df[df["StockCode"].str[:5].str.isdigit()]
print("After removing fees, postage and other codes:", len(df))

df["Cancelled"] = df["Invoice"].str.startswith("C").astype(int)

df = df[df["Invoice"] != "556444"]
print("After removing the wrong price order:", len(df))

df["Description"] = df["Description"].str.strip()
df["Revenue"] = (df["Quantity"] * df["Price"]).round(2)
df["Month"] = df["InvoiceDate"].dt.strftime("%Y-%m")
df["Customer ID"] = df["Customer ID"].astype("Int64")
df = df.rename(columns={"Customer ID": "CustomerID"})

df.to_csv("data/processed/sales_clean.csv", index=False)

conn = sqlite3.connect("data/processed/retail.db")
df.to_sql("sales", conn, if_exists="replace", index=False)
conn.close()
print("Saved to data/processed")
