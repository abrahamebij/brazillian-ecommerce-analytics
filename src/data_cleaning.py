
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
OUTPUT = ROOT / "data" / "processed"

OUTPUT.mkdir(parents=True, exist_ok=True)


def load_csv(filename):
    path = RAW / filename

    if not path.exists():
        raise FileNotFoundError(f"Missing dataset: {path}")

    return pd.read_csv(path)


def save_csv(df, filename):
    df.to_csv(OUTPUT / filename, index=False)
    print(f"Saved {filename}: {len(df):,} rows")


print("Starting Olist data preparation...")

# 1. Load datasets
orders = load_csv("olist_orders_dataset.csv")
customers = load_csv("olist_customers_dataset.csv")
items = load_csv("olist_order_items_dataset.csv")
payments = load_csv("olist_order_payments_dataset.csv")
reviews = load_csv("olist_order_reviews_dataset.csv")
products = load_csv("olist_products_dataset.csv")
sellers = load_csv("olist_sellers_dataset.csv")
translations = load_csv("product_category_name_translation.csv")

# 2. Remove duplicate records
orders = orders.drop_duplicates(subset="order_id")
customers = customers.drop_duplicates(subset="customer_id")
products = products.drop_duplicates(subset="product_id")
sellers = sellers.drop_duplicates(subset="seller_id")
translations = translations.drop_duplicates(
    subset="product_category_name"
)

# 3. Convert order dates
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in date_columns:
    orders[column] = pd.to_datetime(
        orders[column], errors="coerce"
    )

# 4. Translate product categories
products = products.merge(
    translations,
    on="product_category_name",
    how="left"
)

products["product_category_name_english"] = (
    products["product_category_name_english"]
    .fillna("unknown")
)

# 5. Aggregate payments per order
payment_summary = payments.groupby("order_id").agg(
    total_payment=("payment_value", "sum"),
    payment_count=("payment_sequential", "count"),
    payment_installments=("payment_installments", "max")
).reset_index()

# 6. Aggregate items per order
item_summary = items.groupby("order_id").agg(
    item_count=("order_item_id", "count"),
    total_product_value=("price", "sum"),
    total_freight=("freight_value", "sum")
).reset_index()

# 7. Aggregate reviews per order
review_summary = reviews.groupby("order_id").agg(
    average_review_score=("review_score", "mean"),
    review_count=("review_id", "count")
).reset_index()

# 8. Create the order-level analytical table
order_summary = (
    orders
    .merge(customers, on="customer_id", how="left")
    .merge(payment_summary, on="order_id", how="left")
    .merge(item_summary, on="order_id", how="left")
    .merge(review_summary, on="order_id", how="left")
)

# 9. Calculate delivery metrics
order_summary["delivery_days"] = (
    order_summary["order_delivered_customer_date"]
    - order_summary["order_purchase_timestamp"]
).dt.total_seconds() / 86400

order_summary["late_delivery"] = pd.NA

valid_delivery = (
    order_summary["order_delivered_customer_date"].notna()
    & order_summary["order_estimated_delivery_date"].notna()
)

order_summary.loc[valid_delivery, "late_delivery"] = (
    order_summary.loc[
        valid_delivery, "order_delivered_customer_date"
    ]
    > order_summary.loc[
        valid_delivery, "order_estimated_delivery_date"
    ]
)

# 10. Save cleaned relational tables
save_csv(orders, "orders.csv")
save_csv(customers, "customers.csv")
save_csv(items, "order_items.csv")
save_csv(payments, "payments.csv")
save_csv(reviews, "reviews.csv")
save_csv(products, "products.csv")
save_csv(sellers, "sellers.csv")

# 11. Save the analytical table
save_csv(order_summary, "order_summary.csv")

print("\nDATA PREPARATION COMPLETED")
print("Output directory:", OUTPUT)
print("Order summary columns:", list(order_summary.columns))
