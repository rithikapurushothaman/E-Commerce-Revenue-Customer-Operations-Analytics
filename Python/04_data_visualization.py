
# PHASE 4: DATA VISUALIZATION

# 1. IMPORT THE LIBRARIES

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


# 2. LOAD THE CLEANED DATASETS

customers_df = pd.read_csv("cleaned_data/olist_customers_dataset.csv")
orders_df = pd.read_csv("cleaned_data/olist_orders_dataset.csv")
order_items_df = pd.read_csv("cleaned_data/olist_order_items_dataset.csv")
order_payments_df = pd.read_csv("cleaned_data/olist_order_payments_dataset.csv")
order_reviews_df = pd.read_csv("cleaned_data/olist_order_reviews_dataset.csv")
products_df = pd.read_csv("cleaned_data/olist_products_dataset.csv")
sellers_df = pd.read_csv("cleaned_data/olist_sellers_dataset.csv")
category_translation_df = pd.read_csv("cleaned_data/product_category_name_translation.csv")


# 3. PREPARE DATETIME COLUMNS

orders_df["order_purchase_timestamp"] = pd.to_datetime(
    orders_df["order_purchase_timestamp"],
    errors="coerce"
)

orders_df["order_delivered_customer_date"] = pd.to_datetime(
    orders_df["order_delivered_customer_date"],
    errors="coerce"
)


# PRACTICAL 1 & 2: SALES BY PRODUCT CATEGORY - CUSTOMIZED BAR CHART


# 4. PREPARE SAMPLE CATEGORY SALES DATA

categories = [
    "Health & Beauty",
    "Watches & Gifts",
    "Bed, Bath & Table",
    "Sports & Leisure"
]

sales = [
    1258681.34,
    1205005.68,
    1036988.68,
    988048.97
]


# 5. CREATE THE CUSTOMIZED BAR CHART

plt.figure(figsize=(10, 5))

plt.bar(
    categories,
    sales,
    color=["skyblue", "orange", "lightgreen", "salmon"]
)

plt.title("Sales by Product Category")
plt.xlabel("Product Categories")
plt.ylabel("Sales Value (R$)")

plt.bar_label(
    plt.gca().containers[0],
    labels=[f"{value:,.0f}" for value in sales]
)

plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.gca().yaxis.set_major_formatter(
    ticker.FuncFormatter(lambda x, pos: f"{x / 1000000:.1f}M")
)

plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# PRACTICAL 3: MONTHLY PAYMENT VALUE - SAMPLE DATA


# 6. PREPARE SAMPLE MONTHLY DATA

months = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
]

payment_values = [
    100000, 120000, 150000, 180000,
    200000, 220000, 250000, 270000,
    300000, 320000, 350000, 380000
]


# 7. CREATE THE SAMPLE LINE CHART

plt.figure(figsize=(10, 5))

plt.plot(
    months,
    payment_values,
    marker="o"
)

plt.title("Monthly Payment Value - Sample Data")
plt.xlabel("Month")
plt.ylabel("Payment Value (R$)")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 4: MONTHLY PAYMENT VALUE - ACTUAL OLIST DATA


# 8. MERGE ORDERS AND PAYMENTS

merged_df = pd.merge(
    orders_df,
    order_payments_df,
    on="order_id",
    how="inner"
)


# 9. GROUP PAYMENT VALUE BY MONTH

merged_df["month"] = (
    merged_df["order_purchase_timestamp"].dt.to_period("M")
)

monthly_sales = (
    merged_df.groupby("month")["payment_value"].sum()
)


# 10. CREATE THE ACTUAL MONTHLY PAYMENT LINE CHART

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_sales.index.astype(str),
    monthly_sales.values,
    marker="o"
)

plt.title("Monthly Payment Value - Olist E-Commerce")
plt.xlabel("Month")
plt.ylabel("Payment Value (R$)")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 5: MONTHLY ORDER COUNT - ACTUAL OLIST DATA


# 11. GROUP ORDERS BY MONTH

orders_df["month"] = (
    orders_df["order_purchase_timestamp"].dt.to_period("M")
)

monthly_orders = (
    orders_df.groupby("month")["order_id"].count()
)


# 12. CREATE THE MONTHLY ORDER COUNT LINE CHART

plt.figure(figsize=(12, 5))

plt.plot(
    monthly_orders.index.astype(str),
    monthly_orders.values,
    marker="o"
)

plt.title("Monthly Order Count - Olist E-Commerce")
plt.xlabel("Month")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 6: CUSTOMER SPENDING DISTRIBUTION


# 13. CONNECT CUSTOMERS, ORDERS AND PAYMENTS

customer_orders_df = orders_df[
    ["order_id", "customer_id"]
].merge(
    customers_df[
        ["customer_id", "customer_unique_id"]
    ],
    on="customer_id",
    how="inner"
)

customer_spending_df = customer_orders_df.merge(
    order_payments_df[
        ["order_id", "payment_value"]
    ],
    on="order_id",
    how="inner"
)


# 14. CALCULATE TOTAL SPENDING PER CUSTOMER

customer_spending_totals = (
    customer_spending_df.groupby("customer_unique_id")["payment_value"]
    .sum()
)


# 15. CREATE THE CUSTOMER SPENDING HISTOGRAM

plt.figure(figsize=(10, 5))

plt.hist(
    customer_spending_totals,
    bins=30,
    edgecolor="black"
)

plt.title("Customer Spending Distribution")
plt.xlabel("Total Customer Spending (R$)")
plt.ylabel("Number of Customers")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 7: REPEAT VS ONE-TIME CUSTOMER ANALYSIS


# 16. CALCULATE CUSTOMER ORDER FREQUENCY

customer_order_counts = (
    customers_df.groupby("customer_unique_id")["customer_id"]
    .count()
)

repeat_customers = (customer_order_counts > 1).sum()
one_time_customers = (customer_order_counts == 1).sum()


# 17. PREPARE CUSTOMER TYPE DATA

customer_types = [
    "One-Time Customers",
    "Repeat Customers"
]

customer_counts = [
    one_time_customers,
    repeat_customers
]


# 18. CREATE THE CUSTOMER TYPE BAR CHART

plt.figure(figsize=(8, 5))

plt.bar(
    customer_types,
    customer_counts,
    color=["skyblue", "orange"]
)

plt.title("One-Time vs Repeat Customers")
plt.xlabel("Customer Type")
plt.ylabel("Number of Customers")

plt.bar_label(plt.gca().containers[0], fmt="%.0f")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 8: PRODUCT CATEGORY SALES ANALYSIS


# 19. CONNECT PRODUCTS, CATEGORY TRANSLATION AND ORDER ITEMS

products_with_category = products_df.merge(
    category_translation_df,
    on="product_category_name",
    how="left"
)

product_sales_df = order_items_df.merge(
    products_with_category[
        ["product_id", "product_category_name_english"]
    ],
    on="product_id",
    how="left"
)


# 20. CALCULATE SALES BY PRODUCT CATEGORY

category_sales = (
    product_sales_df.groupby("product_category_name_english")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)


# 21. CREATE THE PRODUCT CATEGORY SALES BAR CHART

plt.figure(figsize=(12, 6))

plt.bar(
    category_sales.index,
    category_sales.values,
    color="skyblue"
)

plt.title("Top 10 Product Categories by Sales Value")
plt.xlabel("Product Category")
plt.ylabel("Sales Value (R$)")

plt.xticks(rotation=45, ha="right")
plt.grid(axis="y", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()


# PRACTICAL 9: PAYMENT TYPE DISTRIBUTION


# 22. COUNT PAYMENT RECORDS BY PAYMENT TYPE

payment_type_counts = (
    order_payments_df["payment_type"].value_counts()
)


# 23. CREATE THE PAYMENT TYPE BAR CHART

plt.figure(figsize=(9, 5))

plt.bar(
    payment_type_counts.index,
    payment_type_counts.values,
    color="lightgreen"
)

plt.title("Payment Type Distribution")
plt.xlabel("Payment Type")
plt.ylabel("Number of Payment Records")

plt.bar_label(plt.gca().containers[0], fmt="%.0f")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 10: SELLER PERFORMANCE ANALYSIS


# 24. CONNECT ORDER ITEMS WITH SELLERS

seller_sales_df = order_items_df.merge(
    sellers_df[
        ["seller_id", "seller_city", "seller_state"]
    ],
    on="seller_id",
    how="left"
)


# 25. CALCULATE TOTAL SALES PER SELLER

seller_sales = (
    seller_sales_df.groupby("seller_id")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)


# 26. CREATE THE SELLER PERFORMANCE BAR CHART

plt.figure(figsize=(10, 6))

plt.barh(
    seller_sales.index.astype(str),
    seller_sales.values,
    color="salmon"
)

plt.title("Top 10 Sellers by Sales Value")
plt.xlabel("Sales Value (R$)")
plt.ylabel("Seller ID")

plt.gca().invert_yaxis()
plt.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()
plt.show()


# PRACTICAL 11: DELIVERY TIME DISTRIBUTION


# 27. SELECT DELIVERED ORDERS WITH VALID DATES

delivered_orders_df = orders_df[
    orders_df["order_status"] == "delivered"
].copy()

valid_delivery_df = delivered_orders_df.dropna(
    subset=[
        "order_purchase_timestamp",
        "order_delivered_customer_date"
    ]
).copy()


# 28. CALCULATE DELIVERY DURATION IN DAYS

valid_delivery_df["Delivery_Days"] = (
    valid_delivery_df["order_delivered_customer_date"].dt.normalize()
    - valid_delivery_df["order_purchase_timestamp"].dt.normalize()
).dt.days

valid_delivery_df = valid_delivery_df[
    valid_delivery_df["Delivery_Days"] >= 0
]


# 29. CREATE THE DELIVERY TIME HISTOGRAM

plt.figure(figsize=(10, 5))

plt.hist(
    valid_delivery_df["Delivery_Days"],
    bins=30,
    edgecolor="black"
)

plt.title("Customer Delivery Time Distribution")
plt.xlabel("Delivery Time (Days)")
plt.ylabel("Number of Orders")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 12: REVIEW SCORE DISTRIBUTION


# 30. COUNT REVIEWS BY SCORE

review_score_counts = (
    order_reviews_df["review_score"]
    .value_counts()
    .sort_index()
)


# 31. CREATE THE REVIEW SCORE BAR CHART

plt.figure(figsize=(8, 5))

plt.bar(
    review_score_counts.index.astype(str),
    review_score_counts.values,
    color="orange"
)

plt.title("Review Score Distribution")
plt.xlabel("Review Score")
plt.ylabel("Number of Reviews")

plt.bar_label(plt.gca().containers[0], fmt="%.0f")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# PRACTICAL 13: GEOGRAPHICAL SALES ANALYSIS


# 32. CONNECT ORDERS WITH CUSTOMERS

customer_order_location_df = orders_df[
    ["order_id", "customer_id"]
].merge(
    customers_df[
        ["customer_id", "customer_state", "customer_city"]
    ],
    on="customer_id",
    how="left"
)


# 33. CONNECT ORDER ITEMS WITH CUSTOMER LOCATIONS

geographical_sales_df = order_items_df.merge(
    customer_order_location_df[
        ["order_id", "customer_state", "customer_city"]
    ],
    on="order_id",
    how="left"
)


# 34. CALCULATE SALES BY CUSTOMER STATE

customer_state_sales = (
    geographical_sales_df.groupby("customer_state")["price"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)


# 35. CREATE THE GEOGRAPHICAL SALES BAR CHART

plt.figure(figsize=(10, 6))

plt.bar(
    customer_state_sales.index,
    customer_state_sales.values,
    color="lightgreen"
)

plt.title("Top 10 Customer States by Sales Value")
plt.xlabel("Customer State")
plt.ylabel("Sales Value (R$)")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()


# 36. FINAL VISUALIZATION MESSAGE

print("\nALL DATA VISUALIZATION PRACTICALS COMPLETED")
print("Total chart windows: 12")
print("Sample demonstration charts: 1")
print("Actual Olist data charts: 11")
