import pandas as pd

orders = pd.read_csv("data/raw/olist_orders_dataset.csv")
items = pd.read_csv("data/raw/olist_order_items_dataset.csv")

print("Orders by status:")
print(orders["order_status"].value_counts(), "\n")

print("First and last order date:")
print(orders["order_purchase_timestamp"].min(), "to", orders["order_purchase_timestamp"].max(), "\n")

merged = orders.merge(items, on="order_id")
print("Total revenue (price only):", round(merged["price"].sum(), 2))
print("Rows in orders:", len(orders), "| rows after join with items:", len(merged))