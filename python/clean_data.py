import os
import pandas as pd

base_path = r"N:\Ecommerce_Analytics\datasets"
output_path = r"N:\Ecommerce_Analytics\python\ecommerce_master_clean.csv"

orders = pd.read_csv(os.path.join(base_path, "olist_orders_dataset.csv"))
customers = pd.read_csv(os.path.join(base_path, "olist_customers_dataset.csv"))
items = pd.read_csv(os.path.join(base_path, "olist_order_items_dataset.csv"))
products = pd.read_csv(os.path.join(base_path, "olist_products_dataset.csv"))
translation = pd.read_csv(os.path.join(base_path, "product_category_name_translation.csv"))
payments = pd.read_csv(os.path.join(base_path, "olist_order_payments_dataset.csv"))

orders = orders[orders["order_status"] == "delivered"].copy()

orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])
orders["order_estimated_delivery_date"] = pd.to_datetime(orders["order_estimated_delivery_date"])

orders["order_month"] = orders["order_purchase_timestamp"].dt.to_period("M").astype(str)
orders["delivery_status"] = orders.apply(
    lambda x: "Late Delivery" if x["order_delivered_customer_date"] > x["order_estimated_delivery_date"] else "On-Time Delivery",
    axis=1,
)

products = products.merge(translation, on="product_category_name", how="left")
products["category"] = products["product_category_name_english"].fillna("Unknown")

# Oru order-ku primary payment method edukkurathu
primary_payment = payments.groupby("order_id")["payment_type"].first().reset_index()

df = orders.merge(customers[["customer_id", "customer_unique_id", "customer_state"]], on="customer_id", how="left")
df = df.merge(items[["order_id", "product_id", "price", "freight_value"]], on="order_id", how="inner")
df = df.merge(products[["product_id", "category"]], on="product_id", how="left")
df = df.merge(primary_payment, on="order_id", how="left")

df["total_amount"] = df["price"] + df["freight_value"]

df.to_csv(output_path, index=False)
print("Updated with payment_type & delivery_status! Shape:", df.shape)