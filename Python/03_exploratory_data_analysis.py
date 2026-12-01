
import pandas as pd
from pathlib import Path


# ============================================================
# PROJECT SETUP
# ============================================================

# Define project and data directories

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "cleaned_data"

print("Cleaned dataset folder:", DATA_DIR)


# ============================================================
# LOAD CLEANED DATASETS
# ============================================================

customers_df = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
geolocation_df = pd.read_csv(DATA_DIR / "olist_geolocation_dataset.csv")
order_items_df = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv")
order_payments_df = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")
order_reviews_df = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")
orders_df = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")
products_df = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")
sellers_df = pd.read_csv(DATA_DIR / "olist_sellers_dataset.csv")
category_translation_df = pd.read_csv(DATA_DIR / "product_category_name_translation.csv")

print("\nAll nine cleaned datasets loaded successfully.")


# Convert order-related timestamp columns to datetime

datetime_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

for column in datetime_columns:
    orders_df[column] = pd.to_datetime(
        orders_df[column],
        errors="coerce"
    )



# ============================================================
# DATASET DIMENSIONS
# ============================================================

datasets = {
    "Customers": customers_df,
    "Geolocation": geolocation_df,
    "Order Items": order_items_df,
    "Order Payments": order_payments_df,
    "Order Reviews": order_reviews_df,
    "Orders": orders_df,
    "Products": products_df,
    "Sellers": sellers_df,
    "Category Translation": category_translation_df
}

print("\nDATASET DIMENSIONS")
print("-" * 50)

for name, df in datasets.items():
    rows, columns = df.shape
    print(f"{name}: {rows} rows, {columns} columns")


# ============================================================
# BUSINESS OVERVIEW METRICS
# ============================================================

# 1. Total Orders

total_orders = len(orders_df)

print("\nBUSINESS OVERVIEW")
print("-" * 50)
print("Total Orders:", total_orders)


# 2. Total Customers

total_customers = len(customers_df)

print("Total Customers:", total_customers)


# 3. Total Unique Customers

total_unique_customers = customers_df["customer_unique_id"].nunique()

print("Total Unique Customers:", total_unique_customers)


# 4. Total Sellers

total_sellers = len(sellers_df)

print("Total Sellers:", total_sellers)


# 5. Total Products

total_products = len(products_df)

print("Total Products:", total_products)


# REVENUE AND ORDER VALUE ANALYSIS
# ================================

# 1. Total Payment Value

total_payment_value = order_payments_df["payment_value"].sum()

print("\nREVENUE AND ORDER VALUE ANALYSIS")
print("-" * 50)
print("Total Payment Value:", round(total_payment_value, 2))


# 2. Calculate total payment for each order

order_totals = order_payments_df.groupby(
    "order_id"
)["payment_value"].sum()


# 3. Calculate Average Order Value (AOV)

average_order_value = order_totals.mean()

print("Average Order Value (AOV):", round(average_order_value, 2))


# 4. Minimum Order Value

minimum_order_value = order_totals.min()

print("Minimum Order Value:", round(minimum_order_value, 2))


# 5. Maximum Order Value

maximum_order_value = order_totals.max()

print("Maximum Order Value:", round(maximum_order_value, 2))


# 6. Order Value Statistical Summary

print("\nORDER VALUE STATISTICAL SUMMARY")
print("-" * 50)

print(order_totals.describe())


# 7. Order Value Distribution

order_value_categories = pd.cut(
    order_totals,
    bins=[-0.01, 100, 500, 1000, float("inf")],
    labels=["Low-value", "Medium-value", "High-value", "Very high-value"]
)

order_value_counts = order_value_categories.value_counts().sort_index()

print("\nORDER VALUE DISTRIBUTION")
print("-" * 50)
print(order_value_counts)


# ============================================================
# MONTHLY REVENUE AND ORDER TRENDS
# ============================================================

# 1. Merge orders and payments

monthly_analysis_df = orders_df[
    ["order_id", "order_purchase_timestamp"]
].merge(
    order_payments_df,
    on="order_id",
    how="inner"
)

print("\nMONTHLY ANALYSIS DATA")
print("-" * 50)
print("Total rows:", len(monthly_analysis_df))
print("Unique orders:", monthly_analysis_df["order_id"].nunique())
print(
    "Missing purchase dates:",
    monthly_analysis_df["order_purchase_timestamp"].isna().sum()
)


# 2. Extract purchase month

monthly_analysis_df["purchase_month"] = (
    monthly_analysis_df["order_purchase_timestamp"].dt.to_period("M")
)

print("\nPURCHASE MONTH")
print("-" * 50)
print(monthly_analysis_df["purchase_month"].head())


# 3. Calculate monthly payment value

monthly_payment_value = monthly_analysis_df.groupby(
    "purchase_month"
)["payment_value"].sum()

print("\nMONTHLY PAYMENT VALUE")
print("-" * 50)
print(monthly_payment_value)


# 4. Calculate monthly order counts

monthly_order_counts = monthly_analysis_df.groupby(
    "purchase_month"
)["order_id"].nunique()

print("\nMONTHLY ORDER COUNTS")
print("-" * 50)
print(monthly_order_counts)


# 5. Calculate monthly average order value

monthly_aov = monthly_payment_value / monthly_order_counts

print("\nMONTHLY AVERAGE ORDER VALUE")
print("-" * 50)
print(monthly_aov.round(2))


# 6. Combine monthly business metrics

monthly_summary = pd.concat(
    [
        monthly_payment_value.rename("Total Payment Value"),
        monthly_order_counts.rename("Total Orders"),
        monthly_aov.rename("Average Order Value")
    ],
    axis=1
)

print("\nMONTHLY BUSINESS SUMMARY")
print("-" * 70)
print(monthly_summary.round(2))


# 7. Check purchase date coverage

print("\nPURCHASE DATE COVERAGE")
print("-" * 50)

print(
    "Earliest purchase date:",
    orders_df["order_purchase_timestamp"].min()
)

print(
    "Latest purchase date:",
    orders_df["order_purchase_timestamp"].max()
)


# 8. Compare monthly orders with payment records

orders_df["purchase_month"] = (
    orders_df["order_purchase_timestamp"].dt.to_period("M")
)

monthly_original_orders = orders_df.groupby(
    "purchase_month"
)["order_id"].nunique()

monthly_order_comparison = pd.concat(
    [
        monthly_original_orders.rename("Original Orders"),
        monthly_order_counts.rename("Orders With Payments")
    ],
    axis=1
)

print("\nMONTHLY ORDER COVERAGE COMPARISON")
print("-" * 60)
print(monthly_order_comparison.tail(6))


# QUARTERLY REVENUE AND ORDER TRENDS
# 1. Extract purchase quarter

monthly_analysis_df["purchase_quarter"] = (
    monthly_analysis_df["order_purchase_timestamp"].dt.to_period("Q")
)

print("\nPURCHASE QUARTER")
print("-" * 50)
print(monthly_analysis_df["purchase_quarter"].head())

# 2. Calculate quarterly payment value

quarterly_payment_value = monthly_analysis_df.groupby(
    "purchase_quarter"
)["payment_value"].sum()

print("\nQUARTERLY PAYMENT VALUE")
print("-" * 50)
print(quarterly_payment_value.round(2))

# 3. Calculate quarterly order counts

quarterly_order_counts = monthly_analysis_df.groupby(
    "purchase_quarter"
)["order_id"].nunique()

print("\nQUARTERLY ORDER COUNTS")
print("-" * 50)
print(quarterly_order_counts)

# 4. Calculate quarterly average order value

quarterly_aov = quarterly_payment_value / quarterly_order_counts

print("\nQUARTERLY AVERAGE ORDER VALUE")
print("-" * 50)
print(quarterly_aov.round(2))

# 5. Create quarterly business summary

quarterly_summary = pd.concat(
    [
        quarterly_payment_value.rename("Total Payment Value"),
        quarterly_order_counts.rename("Total Orders"),
        quarterly_aov.rename("Average Order Value")
    ],
    axis=1
)

print("\nQUARTERLY BUSINESS SUMMARY")
print("-" * 70)
print(quarterly_summary.round(2))

# 6. Validate quarterly calculations

print("\nQUARTERLY VALIDATION")
print("-" * 50)

print(
    "Total quarterly payment value:",
    round(quarterly_payment_value.sum(), 2)
)

print(
    "Total payment value from original dataset:",
    round(order_payments_df["payment_value"].sum(), 2)
)

print(
    "Total quarterly orders:",
    quarterly_order_counts.sum()
)

print(
    "Total unique payment-backed orders:",
    order_payments_df["order_id"].nunique()
)


# YEARLY REVENUE AND ORDER TRENDS
# 1. Extract purchase year

monthly_analysis_df["purchase_year"] = (
    monthly_analysis_df["order_purchase_timestamp"].dt.year
)

print("\nPURCHASE YEAR")
print("-" * 50)
print(monthly_analysis_df["purchase_year"].head())

# 2. Calculate yearly payment value

yearly_payment_value = monthly_analysis_df.groupby(
    "purchase_year"
)["payment_value"].sum()

print("\nYEARLY PAYMENT VALUE")
print("-" * 50)
print(yearly_payment_value.round(2))

# 3. Calculate yearly order counts

yearly_order_counts = monthly_analysis_df.groupby(
    "purchase_year"
)["order_id"].nunique()

print("\nYEARLY ORDER COUNTS")
print("-" * 50)
print(yearly_order_counts)

# 4. Calculate yearly average order value

yearly_aov = yearly_payment_value / yearly_order_counts

print("\nYEARLY AVERAGE ORDER VALUE")
print("-" * 50)
print(yearly_aov.round(2))

# 5. Create yearly business summary

yearly_summary = pd.concat(
    [
        yearly_payment_value.rename("Total Payment Value"),
        yearly_order_counts.rename("Total Orders"),
        yearly_aov.rename("Average Order Value")
    ],
    axis=1
)

print("\nYEARLY BUSINESS SUMMARY")
print("-" * 70)
print(yearly_summary.round(2))

# 6. Validate yearly calculations

print("\nYEARLY VALIDATION")
print("-" * 50)

print(
    "Total yearly payment value:",
    round(yearly_payment_value.sum(), 2)
)

print(
    "Total payment value from original dataset:",
    round(order_payments_df["payment_value"].sum(), 2)
)

print(
    "Total yearly orders:",
    yearly_order_counts.sum()
)

print(
    "Total unique payment-backed orders:",
    order_payments_df["order_id"].nunique()
)

# ============================================================
# CUSTOMER ANALYSIS
# ============================================================

# 1. Total customers vs. unique customers

total_customer_records = len(customers_df)

unique_customers = customers_df["customer_unique_id"].nunique()

print("\nCUSTOMER OVERVIEW")
print("-" * 50)

print("Total Customer Records:", total_customer_records)
print("Total Unique Customers:", unique_customers)
print("Difference:", total_customer_records - unique_customers)

# 2. Identify repeat customers

customer_order_counts = customers_df.groupby(
    "customer_unique_id"
)["customer_id"].count()

repeat_customers = (customer_order_counts > 1).sum()

one_time_customers = (customer_order_counts == 1).sum()

print("\nREPEAT CUSTOMER ANALYSIS")
print("-" * 50)

print("Repeat Customers:", repeat_customers)
print("One-Time Customers:", one_time_customers)

# 3. Calculate repeat customer percentage

repeat_customer_percentage = (
    repeat_customers / unique_customers
) * 100

one_time_customer_percentage = (
    one_time_customers / unique_customers
) * 100

print("\nCUSTOMER RETENTION OVERVIEW")
print("-" * 50)

print(
    "Repeat Customer Percentage:",
    round(repeat_customer_percentage, 2), "%"
)

print(
    "One-Time Customer Percentage:",
    round(one_time_customer_percentage, 2), "%"
)

# 4. Analyse customer order frequency

order_frequency = customer_order_counts.value_counts().sort_index()

print("\nCUSTOMER ORDER FREQUENCY")
print("-" * 50)
print(order_frequency)

# 5. Calculate average orders per customer

average_orders_per_customer = customer_order_counts.mean()

print("\nAVERAGE ORDERS PER CUSTOMER")
print("-" * 50)

print(
    "Average Orders Per Customer:",
    round(average_orders_per_customer, 2)
)

# 6. Find maximum orders placed by a customer

maximum_orders = customer_order_counts.max()

print("\nMAXIMUM CUSTOMER ORDER FREQUENCY")
print("-" * 50)

print("Maximum Orders Placed by a Customer:", maximum_orders)

# 7. Identify the customer with the highest order frequency

most_frequent_customer = customer_order_counts.idxmax()

print("\nMOST FREQUENT CUSTOMER")
print("-" * 50)

print("Customer Unique ID:", most_frequent_customer)
print("Number of Orders:", maximum_orders)

# 8. Calculate total spending per customer

customer_orders_df = orders_df[
    ["order_id", "customer_id"]
].merge(
    customers_df[["customer_id", "customer_unique_id"]],
    on="customer_id",
    how="inner"
)

customer_spending = customer_orders_df.merge(
    order_payments_df[["order_id", "payment_value"]],
    on="order_id",
    how="inner"
)

customer_spending_totals = customer_spending.groupby(
    "customer_unique_id"
)["payment_value"].sum()

print("\nCUSTOMER SPENDING ANALYSIS")
print("-" * 50)
print(customer_spending_totals.describe().round(2))

# 9. Identify the highest-spending customer

highest_spending_customer = customer_spending_totals.idxmax()

highest_customer_spending = customer_spending_totals.max()

print("\nHIGHEST SPENDING CUSTOMER")
print("-" * 50)

print("Customer Unique ID:", highest_spending_customer)
print(
    "Total Spending:",
    round(highest_customer_spending, 2)
)

# 10. Identify top 10 highest-spending customers

top_10_customers = customer_spending_totals.sort_values(
    ascending=False
).head(10)

print("\nTOP 10 HIGHEST-SPENDING CUSTOMERS")
print("-" * 70)
print(top_10_customers.round(2))

# 11. Calculate total spending by top 10 customers

top_10_total_spending = top_10_customers.sum()

print("\nTOP 10 CUSTOMER SPENDING SUMMARY")
print("-" * 50)

print(
    "Total Spending by Top 10 Customers:",
    round(top_10_total_spending, 2)
)

# 12. Calculate top 10 customers' spending contribution

top_10_spending_percentage = (
    top_10_total_spending / customer_spending_totals.sum()
) * 100

print("\nTOP 10 CUSTOMER SPENDING CONTRIBUTION")
print("-" * 50)

print(
    "Top 10 Spending Contribution:",
    round(top_10_spending_percentage, 2),
    "%"
)

# 13. Categorise customers based on total spending

customer_spending_categories = pd.cut(
    customer_spending_totals,
    bins=[-0.01, 100, 500, 1000, float("inf")],
    labels=[
        "Low-spending",
        "Medium-spending",
        "High-spending",
        "Very high-spending"
    ]
)

print("\nCUSTOMER SPENDING CATEGORIES")
print("-" * 50)
print(customer_spending_categories.head())

# 14. Count customers in each spending category

customer_spending_category_counts = (
    customer_spending_categories.value_counts().sort_index()
)

print("\nCUSTOMER SPENDING CATEGORY DISTRIBUTION")
print("-" * 60)
print(customer_spending_category_counts)

# 15. Calculate customer spending category percentages

customer_spending_category_percentage = (
    customer_spending_category_counts /
    customer_spending_category_counts.sum()
) * 100

print("\nCUSTOMER SPENDING CATEGORY PERCENTAGE")
print("-" * 60)
print(customer_spending_category_percentage.round(2))

# 16. Calculate average spending by customer category

average_spending_by_category = customer_spending_totals.groupby(
    customer_spending_categories
).mean()

print("\nAVERAGE SPENDING BY CUSTOMER CATEGORY")
print("-" * 60)
print(average_spending_by_category.round(2))

# 17. Calculate total spending by customer category

total_spending_by_category = customer_spending_totals.groupby(
    customer_spending_categories
).sum()

print("\nTOTAL SPENDING BY CUSTOMER CATEGORY")
print("-" * 60)
print(total_spending_by_category.round(2))

# 18. Calculate spending contribution by customer category

spending_contribution_percentage = (
    total_spending_by_category /
    total_spending_by_category.sum()
) * 100

print("\nCUSTOMER CATEGORY SPENDING CONTRIBUTION")
print("-" * 60)
print(spending_contribution_percentage.round(2))

# 19. Validate customer spending categories

print("\nCUSTOMER SPENDING VALIDATION")
print("-" * 60)

print(
    "Total spending across categories:",
    round(total_spending_by_category.sum(), 2)
)

print(
    "Total customer spending:",
    round(customer_spending_totals.sum(), 2)
)

print(
    "Total customers across categories:",
    customer_spending_category_counts.sum()
)

print(
    "Total customers with payment records:",
    len(customer_spending_totals)
)

# ============================================================
# PRODUCT AND CATEGORY ANALYSIS
# ============================================================

# 1. Total products and product categories

total_products = len(products_df)

unique_product_categories = (
    products_df["product_category_name"].nunique()
)

print("\nPRODUCT OVERVIEW")
print("-" * 50)

print("Total Products:", total_products)

print(
    "Unique Product Categories:",
    unique_product_categories
)

# 2. Count products in each category

product_category_counts = products_df[
    "product_category_name"
].value_counts()

print("\nPRODUCT CATEGORY DISTRIBUTION")
print("-" * 60)
print(product_category_counts)

# 3. Top 10 product categories

top_10_product_categories = product_category_counts.head(10)

print("\nTOP 10 PRODUCT CATEGORIES")
print("-" * 60)
print(top_10_product_categories)

# 4. Bottom 10 product categories

bottom_10_product_categories = product_category_counts.tail(10)

print("\nBOTTOM 10 PRODUCT CATEGORIES")
print("-" * 60)
print(bottom_10_product_categories)

# 5. Check missing product categories

missing_product_categories = products_df[
    "product_category_name"
].isna().sum()

print("\nMISSING PRODUCT CATEGORIES")
print("-" * 60)
print("Products with missing categories:", missing_product_categories)

# 6. Inspect product category translations

print("\nPRODUCT CATEGORY TRANSLATION DATASET")
print("-" * 60)

print(category_translation_df.head())

print("\nTranslation Dataset Shape:")
print(category_translation_df.shape)

# 7. Compare product categories with translation categories

product_categories = set(
    products_df["product_category_name"].dropna().unique()
)

translated_categories = set(
    category_translation_df["product_category_name"]
)

untranslated_categories = product_categories - translated_categories

print("\nCATEGORIES WITHOUT ENGLISH TRANSLATIONS")
print("-" * 60)
print("Number of unmatched categories:", len(untranslated_categories))
print(untranslated_categories)

# 8. Merge products with English category translations

products_translated_df = products_df.merge(
    category_translation_df,
    on="product_category_name",
    how="left"
)

print("\nPRODUCTS WITH ENGLISH CATEGORY TRANSLATIONS")
print("-" * 60)

print(
    products_translated_df[
        [
            "product_category_name",
            "product_category_name_english"
        ]
    ].head(10)
)

print("\nMerged Dataset Shape:")
print(products_translated_df.shape)

# 9. Validate translated product dataset

print("\nPRODUCT TRANSLATION VALIDATION")
print("-" * 60)

print("Original product count:", len(products_df))
print("Merged product count:", len(products_translated_df))

translated_product_count = (
    products_translated_df["product_category_name_english"].notna().sum()
)

missing_translation_count = (
    products_translated_df["product_category_name_english"].isna().sum()
)

print("Products with English translations:", translated_product_count)
print("Products without English translations:", missing_translation_count)

print(
    "Product count preserved:",
    len(products_df) == len(products_translated_df)
)

# 10. Investigate missing English translations

missing_english_translations = products_translated_df[
    products_translated_df["product_category_name_english"].isna()
]

print("\nMISSING ENGLISH TRANSLATION BREAKDOWN")
print("-" * 60)

print(
    "Products with missing Portuguese categories:",
    missing_english_translations["product_category_name"].isna().sum()
)

print(
    "Products with unmatched Portuguese categories:",
    missing_english_translations["product_category_name"].notna().sum()
)

print("\nUnmatched category product counts:")
print(
    missing_english_translations[
        "product_category_name"
    ].value_counts()
)

# 11. Analyse products sold by category

product_sales_df = order_items_df.merge(
    products_translated_df[
        ["product_id", "product_category_name_english"]
    ],
    on="product_id",
    how="left"
)

print("\nPRODUCT SALES DATASET")
print("-" * 60)

print("Total order items:", len(order_items_df))
print("Merged product sales records:", len(product_sales_df))

print("\nFirst 10 rows:")
print(
    product_sales_df[
        ["order_id", "product_id", "price", "product_category_name_english"]
    ].head(10)
)

# 12. Count items sold in each product category

category_items_sold = product_sales_df.groupby(
    "product_category_name_english"
).size().sort_values(ascending=False)

print("\nITEMS SOLD BY PRODUCT CATEGORY")
print("-" * 60)
print(category_items_sold)

# 13. Top 10 best-selling product categories

top_10_selling_categories = category_items_sold.head(10)

print("\nTOP 10 BEST-SELLING PRODUCT CATEGORIES")
print("-" * 60)
print(top_10_selling_categories)

# 14. Calculate sales value by product category

category_sales_value = product_sales_df.groupby(
    "product_category_name_english"
)["price"].sum().sort_values(ascending=False)

print("\nSALES VALUE BY PRODUCT CATEGORY")
print("-" * 60)
print(category_sales_value)

# 15. Top 10 categories by sales value

top_10_categories_by_revenue = category_sales_value.head(10)

print("\nTOP 10 CATEGORIES BY SALES VALUE")
print("-" * 60)
print(top_10_categories_by_revenue)

# 16. Calculate average product price by category

category_average_price = product_sales_df.groupby(
    "product_category_name_english"
)["price"].mean().sort_values(ascending=False)

print("\nAVERAGE PRODUCT PRICE BY CATEGORY")
print("-" * 60)
print(category_average_price)

# 17. Top 10 categories by average product price

top_10_categories_by_average_price = category_average_price.head(10)

print("\nTOP 10 CATEGORIES BY AVERAGE PRODUCT PRICE")
print("-" * 60)
print(top_10_categories_by_average_price)

# 18. Create product category performance summary

category_performance = product_sales_df.groupby(
    "product_category_name_english"
).agg(
    Total_Items_Sold=("product_id", "count"),
    Total_Sales_Value=("price", "sum"),
    Average_Product_Price=("price", "mean")
).sort_values(
    by="Total_Sales_Value",
    ascending=False
)

print("\nPRODUCT CATEGORY PERFORMANCE SUMMARY")
print("-" * 80)
print(category_performance.head(10))

# 19. Calculate category contribution to total sales value

total_product_sales = category_performance[
    "Total_Sales_Value"
].sum()

category_performance["Sales_Contribution_Percentage"] = (
    category_performance["Total_Sales_Value"] /
    total_product_sales
) * 100

print("\nCATEGORY CONTRIBUTION TO TOTAL SALES VALUE")
print("-" * 80)

print(
    category_performance[
        [
            "Total_Sales_Value",
            "Sales_Contribution_Percentage"
        ]
    ].head(10)
)


# 20. Top 10 categories by sales contribution

top_10_categories_by_contribution = (
    category_performance[
        "Sales_Contribution_Percentage"
    ].sort_values(ascending=False).head(10)
)

print("\nTOP 10 CATEGORIES BY SALES CONTRIBUTION")
print("-" * 60)
print(top_10_categories_by_contribution)

# 21. Validate product category performance calculations

print("\nPRODUCT CATEGORY PERFORMANCE VALIDATION")
print("-" * 60)

print(
    "Total items sold in translated categories:",
    category_performance["Total_Items_Sold"].sum()
)

print(
    "Total sales value in translated categories:",
    category_performance["Total_Sales_Value"].sum()
)

print(
    "Total sales contribution percentage:",
    category_performance["Sales_Contribution_Percentage"].sum()
)

# 22. Analyse products without English category translations

untranslated_sales_df = product_sales_df[
    product_sales_df["product_category_name_english"].isna()
]

untranslated_items_count = len(untranslated_sales_df)

untranslated_sales_value = untranslated_sales_df["price"].sum()

print("\nPRODUCTS WITHOUT ENGLISH CATEGORY TRANSLATIONS")
print("-" * 60)

print("Total items:", untranslated_items_count)
print("Total sales value:", untranslated_sales_value)

# 23. Validate complete product sales value

total_sales_from_order_items = order_items_df["price"].sum()

combined_category_sales = (
    category_performance["Total_Sales_Value"].sum()
    + untranslated_sales_value
)

print("\nCOMPLETE PRODUCT SALES VALIDATION")
print("-" * 60)

print("Total sales from order items:", total_sales_from_order_items)
print("Combined translated and untranslated sales:", combined_category_sales)

print(
    "Sales value validation:",
    round(total_sales_from_order_items, 2)
    == round(combined_category_sales, 2)
)

# 24. Analyse individual product sales performance

product_performance = product_sales_df.groupby(
    "product_id"
).agg(
    Total_Items_Sold=("order_id", "count"),
    Total_Sales_Value=("price", "sum"),
    Average_Product_Price=("price", "mean")
).sort_values(
    by="Total_Items_Sold",
    ascending=False
)

print("\nTOP 10 BEST-SELLING INDIVIDUAL PRODUCTS")
print("-" * 80)
print(product_performance.head(10))

# 25. Top 10 individual products by sales value

top_10_products_by_revenue = product_performance.sort_values(
    by="Total_Sales_Value",
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS BY SALES VALUE")
print("-" * 80)
print(top_10_products_by_revenue)

# 26. Top 10 individual products by average selling price

top_10_products_by_average_price = product_performance.sort_values(
    by="Average_Product_Price",
    ascending=False
).head(10)

print("\nTOP 10 PRODUCTS BY AVERAGE SELLING PRICE")
print("-" * 80)
print(top_10_products_by_average_price)

# 27. Analyse product sales distribution

product_sales_frequency = product_performance[
    "Total_Items_Sold"
].value_counts().sort_index()

print("\nPRODUCT SALES FREQUENCY DISTRIBUTION")
print("-" * 60)
print(product_sales_frequency)

# Summary statistics

print("\nPRODUCT SALES FREQUENCY SUMMARY")
print("-" * 60)

print("Total unique products sold:", len(product_performance))
print("Average items sold per product:",
      product_performance["Total_Items_Sold"].mean())
print("Maximum items sold for one product:",
      product_performance["Total_Items_Sold"].max())
print("Minimum items sold for one product:",
      product_performance["Total_Items_Sold"].min())

# 28. Display product sales frequency distribution

print("\nPRODUCT SALES FREQUENCY DISTRIBUTION")
print("-" * 60)
print(product_sales_frequency.head(20))

print("\nProducts sold only once:",
      product_sales_frequency.loc[1])

# 29. Calculate product sales frequency percentages

product_sales_frequency_percentage = (
    product_sales_frequency / product_sales_frequency.sum()
) * 100

print("\nPRODUCT SALES FREQUENCY PERCENTAGE")
print("-" * 60)
print(product_sales_frequency_percentage.head(20))

# Percentage of products sold only once

single_sale_product_percentage = (
    product_sales_frequency.loc[1] /
    product_performance.shape[0]
) * 100

print(
    "\nPercentage of products sold only once:",
    single_sale_product_percentage
)

# 30. Group products by sales frequency

product_sales_frequency_category = pd.cut(
    product_performance["Total_Items_Sold"],
    bins=[0, 1, 5, 20, float("inf")],
    labels=[
        "One-time",
        "Low-frequency",
        "Medium-frequency",
        "High-frequency"
    ]
)

frequency_category_counts = (
    product_sales_frequency_category.value_counts().sort_index()
)

frequency_category_percentage = (
    frequency_category_counts /
    frequency_category_counts.sum()
) * 100

frequency_category_summary = pd.concat(
    [
        frequency_category_counts.rename("Number_of_Products"),
        frequency_category_percentage.rename("Percentage")
    ],
    axis=1
)

print("\nPRODUCT SALES FREQUENCY CATEGORY SUMMARY")
print("-" * 70)
print(frequency_category_summary)

# 31. Calculate sales value by product frequency category

product_frequency_analysis = product_performance.copy()

product_frequency_analysis["Sales_Frequency_Category"] = (
    product_sales_frequency_category
)

frequency_category_sales = product_frequency_analysis.groupby(
    "Sales_Frequency_Category",
    observed=False
).agg(
    Total_Products=("Total_Sales_Value", "count"),
    Total_Items_Sold=("Total_Items_Sold", "sum"),
    Total_Sales_Value=("Total_Sales_Value", "sum"),
    Average_Sales_Value=("Total_Sales_Value", "mean")
)

frequency_category_sales["Sales_Contribution_Percentage"] = (
    frequency_category_sales["Total_Sales_Value"] /
    frequency_category_sales["Total_Sales_Value"].sum()
) * 100

print("\nSALES PERFORMANCE BY PRODUCT FREQUENCY CATEGORY")
print("-" * 90)
print(frequency_category_sales.to_string())

# 32. Identify high-value products with low sales frequency

high_value_low_frequency_products = product_performance[
    (product_performance["Total_Items_Sold"] <= 5) &
    (product_performance["Total_Sales_Value"] >= 1000)
].sort_values(
    by="Total_Sales_Value",
    ascending=False
)

print("\nHIGH-VALUE PRODUCTS WITH LOW SALES FREQUENCY")
print("-" * 90)
print(high_value_low_frequency_products.head(20).to_string())

print("\nHIGH-VALUE LOW-FREQUENCY PRODUCT SUMMARY")
print("-" * 90)

print(
    "Total products identified:",
    len(high_value_low_frequency_products)
)

print(
    "Total sales value:",
    high_value_low_frequency_products["Total_Sales_Value"].sum()
)

print(
    "Average sales value:",
    high_value_low_frequency_products["Total_Sales_Value"].mean()
)


# 33. Identify high-frequency products with low sales value

high_frequency_low_value_products = product_performance[
    (product_performance["Total_Items_Sold"] > 20) &
    (product_performance["Total_Sales_Value"] < 500)
].sort_values(
    by="Total_Sales_Value",
    ascending=True
)

print("\nHIGH-FREQUENCY PRODUCTS WITH LOW SALES VALUE")
print("-" * 90)
print(high_frequency_low_value_products.head(20).to_string())

print("\nHIGH-FREQUENCY LOW-VALUE PRODUCT SUMMARY")
print("-" * 90)

print(
    "Total products identified:",
    len(high_frequency_low_value_products)
)

print(
    "Total sales value:",
    high_frequency_low_value_products["Total_Sales_Value"].sum()
)

print(
    "Average sales value:",
    high_frequency_low_value_products["Total_Sales_Value"].mean()
)


# 34. Compare high-value low-frequency and high-frequency low-value products

product_group_comparison = pd.DataFrame({
    "Product_Group": [
        "High-value low-frequency",
        "High-frequency low-value"
    ],
    "Total_Products": [
        len(high_value_low_frequency_products),
        len(high_frequency_low_value_products)
    ],
    "Total_Items_Sold": [
        high_value_low_frequency_products["Total_Items_Sold"].sum(),
        high_frequency_low_value_products["Total_Items_Sold"].sum()
    ],
    "Total_Sales_Value": [
        high_value_low_frequency_products["Total_Sales_Value"].sum(),
        high_frequency_low_value_products["Total_Sales_Value"].sum()
    ],
    "Average_Sales_Value": [
        high_value_low_frequency_products["Total_Sales_Value"].mean(),
        high_frequency_low_value_products["Total_Sales_Value"].mean()
    ]
})

print("\nPRODUCT GROUP PERFORMANCE COMPARISON")
print("-" * 100)
print(product_group_comparison.to_string(index=False))



# 35. Final Product and Category Analysis Validation

print("\nFINAL PRODUCT ANALYSIS VALIDATION")
print("-" * 90)

# 1. Validate total item sales value
total_item_sales = order_items_df["price"].sum()

translated_category_sales = category_performance[
    "Total_Sales_Value"
].sum()

untranslated_category_sales = product_sales_df.loc[
    product_sales_df["product_category_name_english"].isna(),
    "price"
].sum()

product_level_sales = product_performance[
    "Total_Sales_Value"
].sum()

print("Total item sales value:", round(total_item_sales, 2))
print("Translated category sales:", round(translated_category_sales, 2))
print("Untranslated category sales:", round(untranslated_category_sales, 2))
print("Product-level sales value:", round(product_level_sales, 2))

print(
    "Translated + untranslated sales:",
    round(translated_category_sales + untranslated_category_sales, 2)
)

# 2. Validation checks
print("\nVALIDATION CHECKS")
print("-" * 90)

print(
    "Product-level sales match total item sales:",
    round(product_level_sales, 2) == round(total_item_sales, 2)
)

print(
    "Translated + untranslated sales match total item sales:",
    round(translated_category_sales + untranslated_category_sales, 2)
    == round(total_item_sales, 2)
)

print(
    "Product sales frequency count matches unique products:",
    product_sales_frequency.sum() == len(product_performance)
)

# 3. Final product analysis summary
print("\nFINAL PRODUCT AND CATEGORY ANALYSIS SUMMARY")
print("-" * 90)

print("Total products in catalogue:", len(products_df))
print("Total unique products sold:", len(product_performance))
print("Total order items:", len(order_items_df))
print("Total translated categories:", category_performance.shape[0])
print("Products sold only once:", product_sales_frequency.loc[1])
print(
    "Percentage of products sold only once:",
    round(single_sale_product_percentage, 2), "%"
)

print(
    "High-value low-frequency products:",
    len(high_value_low_frequency_products)
)

print(
    "High-frequency low-value products:",
    len(high_frequency_low_value_products)
)

print("\nPRODUCT ANALYSIS VALIDATION COMPLETED")





# =========================================================
# PAYMENT ANALYSIS
# =========================================================


# 1. PAYMENT DATASET OVERVIEW
# ---------------------------------------------------------

print("\n1. PAYMENT DATASET OVERVIEW")
print("-" * 90)

print("Total payment records:", len(order_payments_df))
print("Unique payment-backed orders:", order_payments_df["order_id"].nunique())
print("Number of columns:", len(order_payments_df.columns))

print("\nPayment dataset information:")
order_payments_df.info()

print("\nPayment dataset:")
print(order_payments_df.head())

print("\nMissing values in payment dataset:")
print(order_payments_df.isnull().sum())



# 2. PAYMENT METHOD DISTRIBUTION
# ---------------------------------------------------------

print("\n2. PAYMENT METHOD DISTRIBUTION")
print("-" * 90)

payment_method_counts = (
    order_payments_df["payment_type"]
    .value_counts()
)

payment_method_percentage = (
    payment_method_counts / len(order_payments_df)
) * 100

payment_method_distribution = pd.DataFrame({
    "Payment Records": payment_method_counts,
    "Percentage": payment_method_percentage
})

print(payment_method_distribution)


# 3. PAYMENT VALUE BY PAYMENT METHOD
# ---------------------------------------------------------

print("\n3. PAYMENT VALUE BY PAYMENT METHOD")
print("-" * 90)

payment_method_performance = order_payments_df.groupby(
    "payment_type"
).agg(
    Total_Payment_Value=("payment_value", "sum"),
    Average_Payment_Value=("payment_value", "mean"),
    Total_Payment_Records=("payment_value", "count"),
    Unique_Orders=("order_id", "nunique")
)

payment_method_performance["Payment_Contribution_Percentage"] = (
    payment_method_performance["Total_Payment_Value"] /
    payment_method_performance["Total_Payment_Value"].sum()
) * 100

payment_method_performance = payment_method_performance.sort_values(
    by="Total_Payment_Value",
    ascending=False
)

print(payment_method_performance)


# 4. OVERALL PAYMENT STATISTICS
# ---------------------------------------------------------

print("\n4. OVERALL PAYMENT STATISTICS")
print("-" * 90)

total_payment_value = order_payments_df["payment_value"].sum()
average_payment_value = order_payments_df["payment_value"].mean()
median_payment_value = order_payments_df["payment_value"].median()
minimum_payment_value = order_payments_df["payment_value"].min()
maximum_payment_value = order_payments_df["payment_value"].max()

print("Total payment value:", total_payment_value)
print("Average payment record value:", average_payment_value)
print("Median payment value:", median_payment_value)
print("Minimum payment value:", minimum_payment_value)
print("Maximum payment value:", maximum_payment_value)

print("\nPayment value statistical summary:")
print(order_payments_df["payment_value"].describe())


# 5. PAYMENT INSTALLMENT ANALYSIS
# ---------------------------------------------------------

print("\n5. PAYMENT INSTALLMENT ANALYSIS")
print("-" * 90)

installment_counts = (
    order_payments_df["payment_installments"]
    .value_counts()
    .sort_index()
)

installment_percentage = (
    installment_counts / len(order_payments_df)
) * 100

installment_distribution = pd.DataFrame({
    "Payment Records": installment_counts,
    "Percentage": installment_percentage
})

print("Payment records by installment count:")
print(installment_distribution)

print("\nAverage installments:",
      order_payments_df["payment_installments"].mean())

print("Median installments:",
      order_payments_df["payment_installments"].median())

print("Minimum installments:",
      order_payments_df["payment_installments"].min())

print("Maximum installments:",
      order_payments_df["payment_installments"].max())


# 6. PAYMENT VALUE BY INSTALLMENT COUNT
# ---------------------------------------------------------

print("\n6. PAYMENT VALUE BY INSTALLMENT COUNT")
print("-" * 90)

payment_by_installments = order_payments_df.groupby(
    "payment_installments"
).agg(
    Total_Payment_Value=("payment_value", "sum"),
    Average_Payment_Value=("payment_value", "mean"),
    Total_Payment_Records=("payment_value", "count"),
    Unique_Orders=("order_id", "nunique")
).sort_index()

print(payment_by_installments)


# 7. PAYMENT VALUE DISTRIBUTION
# ---------------------------------------------------------

print("\n7. PAYMENT VALUE DISTRIBUTION")
print("-" * 90)

payment_value_categories = pd.cut(
    order_payments_df["payment_value"],
    bins=[-0.01, 100, 500, 1000, float("inf")],
    labels=[
        "Low (0-100]",
        "Medium (100-500]",
        "High (500-1000]",
        "Very High (>1000)"
    ]
)

payment_value_category_counts = (
    payment_value_categories.value_counts().sort_index()
)

payment_value_category_percentage = (
    payment_value_category_counts /
    payment_value_category_counts.sum()
) * 100

payment_value_distribution = pd.DataFrame({
    "Payment Records": payment_value_category_counts,
    "Percentage": payment_value_category_percentage
})

print(payment_value_distribution)


# 8. PAYMENT RECORDS PER ORDER
# ---------------------------------------------------------

print("\n8. PAYMENT RECORDS PER ORDER")
print("-" * 90)

payment_records_per_order = (
    order_payments_df.groupby("order_id")
    .size()
)

payment_record_frequency = (
    payment_records_per_order.value_counts().sort_index()
)

payment_record_frequency_percentage = (
    payment_record_frequency /
    payment_record_frequency.sum()
) * 100

payment_records_distribution = pd.DataFrame({
    "Number of Orders": payment_record_frequency,
    "Percentage": payment_record_frequency_percentage
})

print("Payment record frequency per order:")
print(payment_records_distribution)

print("\nTotal unique payment-backed orders:",
      payment_records_per_order.shape[0])

print("Average payment records per order:",
      payment_records_per_order.mean())

print("Maximum payment records for one order:",
      payment_records_per_order.max())

print("Orders with multiple payment records:",
      (payment_records_per_order > 1).sum())

print("Orders with a single payment record:",
      (payment_records_per_order == 1).sum())


# 9. TOTAL PAYMENT VALUE PER ORDER
# --------------------------------

print("\n9. TOTAL PAYMENT VALUE PER ORDER")
print("-" * 90)

order_payment_totals = (
    order_payments_df.groupby("order_id")["payment_value"]
    .sum()
)

print("Total payment value per order - statistical summary:")
print(order_payment_totals.describe())

print("\nAverage total payment value per order:",
      order_payment_totals.mean())

print("Median total payment value per order:",
      order_payment_totals.median())

print("Minimum total payment value per order:",
      order_payment_totals.min())

print("Maximum total payment value per order:",
      order_payment_totals.max())



# 10. PAYMENT METHODS USED PER ORDER
# ----------------------------------

print("\n10. PAYMENT METHODS USED PER ORDER")
print("-" * 90)

payment_methods_per_order = (
    order_payments_df.groupby("order_id")["payment_type"]
    .nunique()
)

payment_method_frequency_per_order = (
    payment_methods_per_order.value_counts().sort_index()
)

payment_method_frequency_percentage = (
    payment_method_frequency_per_order /
    payment_method_frequency_per_order.sum()
) * 100

payment_methods_per_order_distribution = pd.DataFrame({
    "Number of Orders": payment_method_frequency_per_order,
    "Percentage": payment_method_frequency_percentage
})

print("Number of distinct payment methods used per order:")
print(payment_methods_per_order_distribution)

print("\nOrders using multiple distinct payment methods:",
      (payment_methods_per_order > 1).sum())



# 11. PAYMENT ANALYSIS VALIDATION AND FINAL SUMMARY
# -------------------------------------------------

print("\n11. PAYMENT ANALYSIS VALIDATION")
print("-" * 90)

payment_validation_checks = {

    "Payment method records match total payment records":
        payment_method_counts.sum() == len(order_payments_df),

    "Installment records match total payment records":
        installment_counts.sum() == len(order_payments_df),

    "Payment value categories match total payment records":
        payment_value_category_counts.sum() == len(order_payments_df),

    "Payment value by method matches total payment value":
        round(payment_method_performance["Total_Payment_Value"].sum(), 2)
        == round(total_payment_value, 2),

    "Order payment totals match total payment value":
        round(order_payment_totals.sum(), 2)
        == round(total_payment_value, 2),

    "Payment record frequency matches unique payment-backed orders":
        payment_record_frequency.sum()
        == order_payments_df["order_id"].nunique()
}

print("\nPayment validation results:")

for check, result in payment_validation_checks.items():
    print(f"{check}: {result}")

print("\nALL PAYMENT VALIDATION CHECKS PASSED:",
      all(payment_validation_checks.values()))


print("\nFINAL PAYMENT ANALYSIS SUMMARY")
print("-" * 90)

print("Total payment records:", len(order_payments_df))

print("Unique payment-backed orders:",
      order_payments_df["order_id"].nunique())

print("Total payment value:", round(total_payment_value, 2))

print("Most frequently used payment method:",
      payment_method_counts.idxmax())

print("Payment method with highest payment value:",
      payment_method_performance["Total_Payment_Value"].idxmax())

print("Maximum installment count:",
      order_payments_df["payment_installments"].max())

print("\nPAYMENT ANALYSIS COMPLETED")



# =========================================================
# SELLER ANALYSIS
# =========================================================


# ---------------------------------------------------------
# 1. SELLER DATASET OVERVIEW
# ---------------------------------------------------------

print("\n1. SELLER DATASET OVERVIEW")
print("-" * 90)

print("Total sellers:", len(sellers_df))
print("Number of columns:", len(sellers_df.columns))

print("\nSeller dataset information:")
sellers_df.info()

print("\nSeller dataset:")
print(sellers_df.head())

print("\nMissing values in seller dataset:")
print(sellers_df.isnull().sum())


# ---------------------------------------------------------
# 2. SELLER DISTRIBUTION BY STATE
# ---------------------------------------------------------

print("\n2. SELLER DISTRIBUTION BY STATE")
print("-" * 90)

seller_state_counts = sellers_df["seller_state"].value_counts()

seller_state_percentage = (
    seller_state_counts / len(sellers_df)
) * 100

seller_state_distribution = pd.DataFrame({
    "Number_of_Sellers": seller_state_counts,
    "Percentage": seller_state_percentage
})

print(seller_state_distribution)


# ---------------------------------------------------------
# 3. SELLER DISTRIBUTION BY CITY
# ---------------------------------------------------------

print("\n3. SELLER DISTRIBUTION BY CITY")
print("-" * 90)

seller_city_counts = sellers_df["seller_city"].value_counts()

seller_city_percentage = (
    seller_city_counts / len(sellers_df)
) * 100

seller_city_distribution = pd.DataFrame({
    "Number_of_Sellers": seller_city_counts,
    "Percentage": seller_city_percentage
})

print("Top 10 seller cities:")
print(seller_city_distribution.head(10))

print("\nTotal unique seller cities:",
      sellers_df["seller_city"].nunique())


# ---------------------------------------------------------
# 4. CREATE SELLER SALES DATASET
# ---------------------------------------------------------

print("\n4. CREATE SELLER SALES DATASET")
print("-" * 90)

seller_sales_df = order_items_df.merge(
    sellers_df,
    on="seller_id",
    how="left"
)

print("Original order item records:", len(order_items_df))
print("Merged seller sales records:", len(seller_sales_df))

print("Unique sellers in sales dataset:",
      seller_sales_df["seller_id"].nunique())

print("Missing seller IDs after merge:",
      seller_sales_df["seller_id"].isnull().sum())

print("\nSeller sales dataset:")
print(seller_sales_df.head())


# ---------------------------------------------------------
# 5. SELLER DATASET MERGE VALIDATION
# ---------------------------------------------------------

print("\n5. SELLER DATASET MERGE VALIDATION")
print("-" * 90)

seller_merge_checks = {
    "Merged dataset preserves all order item records":
        len(seller_sales_df) == len(order_items_df),

    "No missing seller IDs after merge":
        seller_sales_df["seller_id"].isnull().sum() == 0,

    "All sellers are represented":
        seller_sales_df["seller_id"].nunique() == len(sellers_df)
}

for check, result in seller_merge_checks.items():
    print(f"{check}: {result}")

print("\nALL SELLER MERGE CHECKS PASSED:",
      all(seller_merge_checks.values()))


# ---------------------------------------------------------
# 6. TOTAL ITEMS SOLD BY SELLER
# ---------------------------------------------------------

print("\n6. TOTAL ITEMS SOLD BY SELLER")
print("-" * 90)

seller_item_counts = (
    seller_sales_df.groupby("seller_id")
    .size()
    .sort_values(ascending=False)
)

print("Total sellers with sales:", seller_item_counts.count())
print("Total items sold:", seller_item_counts.sum())

print("Average items sold per seller:",
      seller_item_counts.mean())

print("Maximum items sold by one seller:",
      seller_item_counts.max())

print("Minimum items sold by one seller:",
      seller_item_counts.min())

print("\nTop 10 sellers by items sold:")
print(seller_item_counts.head(10))


# ---------------------------------------------------------
# 7. UNIQUE ORDERS HANDLED BY SELLER
# ---------------------------------------------------------

print("\n7. UNIQUE ORDERS HANDLED BY SELLER")
print("-" * 90)

seller_order_counts = (
    seller_sales_df.groupby("seller_id")["order_id"]
    .nunique()
    .sort_values(ascending=False)
)

print("Total sellers with orders:", seller_order_counts.count())

print("Total seller-order relationships:",
      seller_order_counts.sum())

print("Average unique orders per seller:",
      seller_order_counts.mean())

print("Maximum unique orders handled by one seller:",
      seller_order_counts.max())

print("Minimum unique orders handled by one seller:",
      seller_order_counts.min())

print("\nTop 10 sellers by unique orders handled:")
print(seller_order_counts.head(10))


# ---------------------------------------------------------
# 8. TOTAL SALES VALUE BY SELLER
# ---------------------------------------------------------

print("\n8. TOTAL SALES VALUE BY SELLER")
print("-" * 90)

seller_sales_value = (
    seller_sales_df.groupby("seller_id")["price"]
    .sum()
    .sort_values(ascending=False)
)

print("Total item sales value:", seller_sales_value.sum())

print("Average sales value per seller:",
      seller_sales_value.mean())

print("Highest seller sales value:",
      seller_sales_value.max())

print("Lowest seller sales value:",
      seller_sales_value.min())

print("\nTop 10 sellers by total sales value:")
print(seller_sales_value.head(10))


# ---------------------------------------------------------
# 9. AVERAGE ITEM PRICE BY SELLER
# ---------------------------------------------------------

print("\n9. AVERAGE ITEM PRICE BY SELLER")
print("-" * 90)

seller_average_item_price = (
    seller_sales_df.groupby("seller_id")["price"]
    .mean()
    .sort_values(ascending=False)
)

print("Overall average item price:",
      seller_sales_df["price"].mean())

print("Average seller-level item price:",
      seller_average_item_price.mean())

print("Highest average item price:",
      seller_average_item_price.max())

print("Lowest average item price:",
      seller_average_item_price.min())

print("\nTop 10 sellers by average item price:")
print(seller_average_item_price.head(10))


# ---------------------------------------------------------
# 10. COMBINED SELLER PERFORMANCE SUMMARY
# ---------------------------------------------------------

print("\n10. COMBINED SELLER PERFORMANCE SUMMARY")
print("-" * 90)

seller_performance = seller_sales_df.groupby(
    "seller_id"
).agg(
    Total_Items_Sold=("order_id", "count"),
    Unique_Orders=("order_id", "nunique"),
    Total_Sales_Value=("price", "sum"),
    Average_Item_Price=("price", "mean")
)

seller_performance["Sales_Contribution_Percentage"] = (
    seller_performance["Total_Sales_Value"] /
    seller_performance["Total_Sales_Value"].sum()
) * 100

seller_performance = seller_performance.sort_values(
    by="Total_Sales_Value",
    ascending=False
)

print("Top 10 seller performance:")
print(seller_performance.head(10))

print("\nTotal sellers analysed:", len(seller_performance))
print("Total items sold:",
      seller_performance["Total_Items_Sold"].sum())

print("Total unique seller-order relationships:",
      seller_performance["Unique_Orders"].sum())

print("Total sales value:",
      seller_performance["Total_Sales_Value"].sum())


# ---------------------------------------------------------
# 11. SELLER SALES CONTRIBUTION AND CUMULATIVE CONTRIBUTION
# ---------------------------------------------------------

print("\n11. SELLER SALES CONTRIBUTION AND CUMULATIVE CONTRIBUTION")
print("-" * 90)

seller_performance = seller_performance.sort_values(
    by="Total_Sales_Value",
    ascending=False
)

seller_performance["Sales_Contribution_Percentage"] = (
    seller_performance["Total_Sales_Value"] /
    seller_performance["Total_Sales_Value"].sum()
) * 100

seller_performance["Cumulative_Sales_Contribution"] = (
    seller_performance["Sales_Contribution_Percentage"].cumsum()
)

print("Top 10 sellers by cumulative sales contribution:")

print(
    seller_performance[
        [
            "Total_Sales_Value",
            "Sales_Contribution_Percentage",
            "Cumulative_Sales_Contribution"
        ]
    ].head(10)
)

print("\nTop 10 sellers' cumulative sales contribution:",
      seller_performance["Cumulative_Sales_Contribution"].head(10).iloc[-1])

print("\nTop 50 sellers' cumulative sales contribution:",
      seller_performance["Cumulative_Sales_Contribution"].head(50).iloc[-1])


# ---------------------------------------------------------
# 12. SELLER PERFORMANCE CATEGORIES
# ---------------------------------------------------------

print("\n12. SELLER PERFORMANCE CATEGORIES")
print("-" * 90)

seller_performance["Performance_Category"] = pd.qcut(
    seller_performance["Total_Sales_Value"].rank(method="first"),
    q=4,
    labels=[
        "Low-performing",
        "Medium-performing",
        "High-performing",
        "Top-performing"
    ]
)

seller_category_counts = (
    seller_performance["Performance_Category"]
    .value_counts()
    .sort_index()
)

seller_category_percentage = (
    seller_category_counts / seller_category_counts.sum()
) * 100

seller_category_performance = seller_performance.groupby(
    "Performance_Category",
    observed=False
).agg(
    Total_Sellers=("Total_Sales_Value", "count"),
    Total_Items_Sold=("Total_Items_Sold", "sum"),
    Total_Sales_Value=("Total_Sales_Value", "sum"),
    Average_Sales_Value=("Total_Sales_Value", "mean")
)

seller_category_performance["Sales_Contribution_Percentage"] = (
    seller_category_performance["Total_Sales_Value"] /
    seller_performance["Total_Sales_Value"].sum()
) * 100

seller_category_performance["Seller_Percentage"] = (
    seller_category_performance["Total_Sellers"] /
    seller_performance.shape[0]
) * 100

print("Seller count by performance category:")
print(seller_category_counts)

print("\nSeller percentage by performance category:")
print(seller_category_percentage)

print("\nSales performance by seller category:")
print(seller_category_performance)


# ---------------------------------------------------------
# 13. SELLER STATE AND CITY PERFORMANCE
# ---------------------------------------------------------

print("\n13. SELLER STATE AND CITY PERFORMANCE")
print("-" * 90)


# Seller performance by state

seller_state_performance = (
    seller_sales_df.groupby("seller_state")
    .agg(
        Total_Sellers=("seller_id", "nunique"),
        Total_Items_Sold=("seller_id", "size"),
        Unique_Orders=("order_id", "nunique"),
        Total_Sales_Value=("price", "sum"),
        Average_Item_Price=("price", "mean")
    )
    .sort_values(
        by="Total_Sales_Value",
        ascending=False
    )
)

seller_state_performance["Sales_Contribution_Percentage"] = (
    seller_state_performance["Total_Sales_Value"] /
    seller_state_performance["Total_Sales_Value"].sum()
) * 100

print("\nSeller performance by state:")
print(seller_state_performance)


# Seller performance by city

seller_city_performance = (
    seller_sales_df.groupby("seller_city")
    .agg(
        Total_Sellers=("seller_id", "nunique"),
        Total_Items_Sold=("seller_id", "size"),
        Unique_Orders=("order_id", "nunique"),
        Total_Sales_Value=("price", "sum")
    )
    .sort_values(
        by="Total_Sales_Value",
        ascending=False
    )
)

seller_city_performance["Sales_Contribution_Percentage"] = (
    seller_city_performance["Total_Sales_Value"] /
    seller_city_performance["Total_Sales_Value"].sum()
) * 100

print("\nTop 10 seller cities by sales value:")
print(seller_city_performance.head(10))


# ---------------------------------------------------------
# 14. FINAL SELLER ANALYSIS VALIDATION AND SUMMARY
# ---------------------------------------------------------

print("\n14. FINAL SELLER ANALYSIS VALIDATION")
print("-" * 90)

total_item_sales = order_items_df["price"].sum()

seller_validation_checks = {

    "Seller item counts match total order items":
        seller_performance["Total_Items_Sold"].sum()
        == len(order_items_df),

    "Seller sales value matches total item sales":
        round(seller_performance["Total_Sales_Value"].sum(), 2)
        == round(total_item_sales, 2),

    "Seller category counts match total sellers":
        seller_category_performance["Total_Sellers"].sum()
        == len(seller_performance),

    "State sales value matches total item sales":
        round(seller_state_performance["Total_Sales_Value"].sum(), 2)
        == round(total_item_sales, 2),

    "City sales value matches total item sales":
        round(seller_city_performance["Total_Sales_Value"].sum(), 2)
        == round(total_item_sales, 2),

    "Seller sales contribution totals 100%":
        round(
            seller_performance["Sales_Contribution_Percentage"].sum(),
            2
        ) == 100.00
}

print("Seller validation results:")

for check, result in seller_validation_checks.items():
    print(f"{check}: {result}")

print("\nALL SELLER VALIDATION CHECKS PASSED:",
      all(seller_validation_checks.values()))


print("\nFINAL SELLER ANALYSIS SUMMARY")
print("-" * 90)

print("Total sellers analysed:", len(seller_performance))

print("Total items sold:",
      seller_performance["Total_Items_Sold"].sum())

print("Total sales value:", round(total_item_sales, 2))

print("Highest sales state:",
      seller_state_performance["Total_Sales_Value"].idxmax())

print("Highest sales city:",
      seller_city_performance["Total_Sales_Value"].idxmax())

print("Number of top-performing sellers:",
      seller_category_performance.loc[
          "Top-performing", "Total_Sellers"
      ])

print("\nSELLER ANALYSIS COMPLETED")



# ============================================================
# DELIVERY ANALYSIS
# ============================================================

# 1. DELIVERY DATASET OVERVIEW

print("\n" + "=" * 60)
print("DELIVERY ANALYSIS")
print("=" * 60)

print("\n1. DELIVERY DATASET OVERVIEW")

print("\nOrders dataset shape:")
print(orders_df.shape)

print("\nOrder status distribution:")
print(orders_df["order_status"].value_counts())

print("\nMissing delivery-related values:")
delivery_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

print(orders_df[delivery_columns].isnull().sum())


# 2. DELIVERED ORDERS OVERVIEW

print("\n2. DELIVERED ORDERS OVERVIEW")

delivered_orders_df = orders_df[
    orders_df["order_status"] == "delivered"
].copy()

print("\nTotal delivered orders:")
print(len(delivered_orders_df))

print("\nDelivered orders with customer delivery date:")
print(
    delivered_orders_df[
        "order_delivered_customer_date"
    ].notna().sum()
)

print("\nDelivered orders with carrier delivery date:")
print(
    delivered_orders_df[
        "order_delivered_carrier_date"
    ].notna().sum()
)

print("\nDelivered orders with estimated delivery date:")
print(
    delivered_orders_df[
        "order_estimated_delivery_date"
    ].notna().sum()
)


# 3. DELIVERY TIME CALCULATION

print("\n3. DELIVERY TIME CALCULATION")

# Calculate the time taken from purchase to customer delivery.

delivered_orders_df["Delivery_Days"] = (
    delivered_orders_df["order_delivered_customer_date"] -
    delivered_orders_df["order_purchase_timestamp"]
).dt.total_seconds() / 86400

valid_delivery_time = delivered_orders_df[
    delivered_orders_df["Delivery_Days"].notna()
].copy()

print("\nValid delivery time records:")
print(len(valid_delivery_time))

print("\nDelivery time statistics (days):")
print(valid_delivery_time["Delivery_Days"].describe())

print("\nAverage customer delivery time:")
print(valid_delivery_time["Delivery_Days"].mean())

print("\nMedian customer delivery time:")
print(valid_delivery_time["Delivery_Days"].median())

print("\nMinimum customer delivery time:")
print(valid_delivery_time["Delivery_Days"].min())

print("\nMaximum customer delivery time:")
print(valid_delivery_time["Delivery_Days"].max())


# 4. CARRIER HANDOVER TIME CALCULATION

print("\n4. CARRIER HANDOVER TIME CALCULATION")

# Calculate the time between purchase and carrier handover.

delivered_orders_df["Carrier_Handover_Days"] = (
    delivered_orders_df["order_delivered_carrier_date"] -
    delivered_orders_df["order_purchase_timestamp"]
).dt.total_seconds() / 86400

valid_carrier_time = delivered_orders_df[
    delivered_orders_df["Carrier_Handover_Days"].notna()
].copy()

print("\nValid carrier handover records:")
print(len(valid_carrier_time))

print("\nCarrier handover time statistics (days):")
print(valid_carrier_time["Carrier_Handover_Days"].describe())

print("\nAverage carrier handover time:")
print(valid_carrier_time["Carrier_Handover_Days"].mean())


# 5. ACTUAL DELIVERY VS ESTIMATED DELIVERY

print("\n5. ACTUAL DELIVERY VS ESTIMATED DELIVERY")

# Compare calendar dates rather than exact timestamps.
# This avoids classifying delivery on the estimated date as late
# simply because the delivery timestamp is later than midnight.

delivered_orders_df["Delivery_Delay_Days"] = (
    delivered_orders_df["order_delivered_customer_date"].dt.normalize() -
    delivered_orders_df["order_estimated_delivery_date"].dt.normalize()
).dt.total_seconds() / 86400

valid_delivery_comparison = delivered_orders_df[
    delivered_orders_df["Delivery_Delay_Days"].notna()
].copy()

# Classify delivery performance.

def classify_delivery(delay):
    if delay < 0:
        return "Delivered Early"
    elif delay == 0:
        return "Delivered On Time"
    else:
        return "Delivered Late"

valid_delivery_comparison["Delivery_Status"] = (
    valid_delivery_comparison["Delivery_Delay_Days"].apply(
        classify_delivery
    )
)

print("\nDelivery performance distribution:")
print(
    valid_delivery_comparison["Delivery_Status"].value_counts()
)

print("\nDelivery performance percentage:")
print(
    valid_delivery_comparison["Delivery_Status"].value_counts(
        normalize=True
    ) * 100
)

print("\nAverage delivery difference (days):")
print(valid_delivery_comparison["Delivery_Delay_Days"].mean())

print("\nMedian delivery difference (days):")
print(valid_delivery_comparison["Delivery_Delay_Days"].median())


# 6. DELIVERY DELAY ANALYSIS

print("\n6. DELIVERY DELAY ANALYSIS")

late_deliveries_df = valid_delivery_comparison[
    valid_delivery_comparison["Delivery_Delay_Days"] > 0
].copy()

early_deliveries_df = valid_delivery_comparison[
    valid_delivery_comparison["Delivery_Delay_Days"] < 0
].copy()

on_time_deliveries_df = valid_delivery_comparison[
    valid_delivery_comparison["Delivery_Delay_Days"] == 0
].copy()

print("\nTotal late deliveries:")
print(len(late_deliveries_df))

print("\nTotal early deliveries:")
print(len(early_deliveries_df))

print("\nTotal on-time deliveries:")
print(len(on_time_deliveries_df))

if len(late_deliveries_df) > 0:
    print("\nAverage delay among late deliveries (days):")
    print(late_deliveries_df["Delivery_Delay_Days"].mean())

    print("\nMaximum delivery delay (days):")
    print(late_deliveries_df["Delivery_Delay_Days"].max())
else:
    print("\nNo late deliveries found.")


# 7. MONTHLY DELIVERY ANALYSIS

print("\n7. MONTHLY DELIVERY ANALYSIS")

monthly_delivery_df = valid_delivery_comparison.copy()

monthly_delivery_df["Purchase_Month"] = (
    monthly_delivery_df["order_purchase_timestamp"].dt.to_period("M")
)

monthly_delivery_analysis = (
    monthly_delivery_df.groupby("Purchase_Month")
    .agg(
        Total_Orders=("order_id", "nunique"),
        Average_Delivery_Days=("Delivery_Days", "mean"),
        Average_Delay_Days=("Delivery_Delay_Days", "mean")
    )
    .reset_index()
)

print("\nMonthly delivery analysis:")
print(monthly_delivery_analysis.to_string(index=False))


# 8. DELIVERY ANALYSIS VALIDATION AND FINAL SUMMARY

print("\n8. DELIVERY ANALYSIS VALIDATION AND FINAL SUMMARY")

# Validation 1: Delivered order count.

print(
    "\nValidation 1 - Delivered order count:",
    len(delivered_orders_df) == (
        orders_df["order_status"] == "delivered"
    ).sum()
)

# Validation 2: Valid delivery time records.

print(
    "Validation 2 - Valid delivery time records:",
    len(valid_delivery_time) ==
    delivered_orders_df["Delivery_Days"].notna().sum()
)

# Validation 3: Delivery performance category totals.

print(
    "Validation 3 - Delivery performance totals:",
    len(valid_delivery_comparison) ==
    (
        len(early_deliveries_df) +
        len(on_time_deliveries_df) +
        len(late_deliveries_df)
    )
)

# Validation 4: Monthly order count.

print(
    "Validation 4 - Monthly order count:",
    monthly_delivery_analysis["Total_Orders"].sum() ==
    valid_delivery_comparison["order_id"].nunique()
)

print("\nFINAL DELIVERY ANALYSIS SUMMARY")

print("Total delivered orders:", len(delivered_orders_df))

print("Valid delivery time records:", len(valid_delivery_time))

print(
    "Average customer delivery time (days):",
    round(valid_delivery_time["Delivery_Days"].mean(), 2)
)

print("Delivered early:", len(early_deliveries_df))

print("Delivered on time:", len(on_time_deliveries_df))

print("Delivered late:", len(late_deliveries_df))

print("\nDELIVERY ANALYSIS COMPLETED")



# ============================================================
# REVIEW ANALYSIS
# ============================================================

# 1. REVIEW DATASET OVERVIEW

print("\n" + "=" * 60)
print("REVIEW ANALYSIS")
print("=" * 60)

print("\n1. REVIEW DATASET OVERVIEW")

print("\nReview dataset shape:")
print(order_reviews_df.shape)

print("\nReview dataset columns:")
print(order_reviews_df.columns.tolist())

print("\nFirst five review records:")
print(order_reviews_df.head())

print("\nMissing values in review dataset:")
print(order_reviews_df.isnull().sum())

print("\nTotal review records:")
print(len(order_reviews_df))

print("\nUnique review IDs:")
print(order_reviews_df["review_id"].nunique())

print("\nUnique orders reviewed:")
print(order_reviews_df["order_id"].nunique())


# 2. REVIEW SCORE DISTRIBUTION

print("\n2. REVIEW SCORE DISTRIBUTION")

review_score_distribution = (
    order_reviews_df["review_score"]
    .value_counts()
    .sort_index()
)

print("\nReview score distribution:")
print(review_score_distribution)

print("\nReview score percentages:")
print(
    order_reviews_df["review_score"]
    .value_counts(normalize=True)
    .sort_index() * 100
)

print("\nAverage review score:")
print(order_reviews_df["review_score"].mean())

print("\nMedian review score:")
print(order_reviews_df["review_score"].median())

print("\nMinimum review score:")
print(order_reviews_df["review_score"].min())

print("\nMaximum review score:")
print(order_reviews_df["review_score"].max())


# 3. REVIEW SENTIMENT CATEGORIZATION

print("\n3. REVIEW SENTIMENT CATEGORIZATION")

# Group review scores into three categories.

def classify_review(score):
    if score <= 2:
        return "Negative"
    elif score == 3:
        return "Neutral"
    else:
        return "Positive"


order_reviews_df["Review_Category"] = (
    order_reviews_df["review_score"].apply(classify_review)
)

review_category_distribution = (
    order_reviews_df["Review_Category"].value_counts()
)

print("\nReview category distribution:")
print(review_category_distribution)

print("\nReview category percentages:")
print(
    order_reviews_df["Review_Category"]
    .value_counts(normalize=True) * 100
)


# 4. REVIEW COMMENT ANALYSIS

print("\n4. REVIEW COMMENT ANALYSIS")

print("\nMissing review comment titles:")
print(order_reviews_df["review_comment_title"].isnull().sum())

print("\nAvailable review comment titles:")
print(order_reviews_df["review_comment_title"].notna().sum())

print("\nMissing review comment messages:")
print(order_reviews_df["review_comment_message"].isnull().sum())

print("\nAvailable review comment messages:")
print(order_reviews_df["review_comment_message"].notna().sum())

print("\nSample review comments:")
print(
    order_reviews_df[
        ["review_score", "review_comment_title", "review_comment_message"]
    ].dropna(subset=["review_comment_message"]).head(10)
)


# 5. REVIEW DATE ANALYSIS

print("\n5. REVIEW DATE ANALYSIS")

# Convert review date columns into datetime format.

review_date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

for column in review_date_columns:
    order_reviews_df[column] = pd.to_datetime(
        order_reviews_df[column],
        errors="coerce"
    )

print("\nEarliest review creation date:")
print(order_reviews_df["review_creation_date"].min())

print("\nLatest review creation date:")
print(order_reviews_df["review_creation_date"].max())

print("\nEarliest review answer timestamp:")
print(order_reviews_df["review_answer_timestamp"].min())

print("\nLatest review answer timestamp:")
print(order_reviews_df["review_answer_timestamp"].max())


# 6. REVIEW RESPONSE TIME ANALYSIS

print("\n6. REVIEW RESPONSE TIME ANALYSIS")

# Calculate the time taken to answer a review.

order_reviews_df["Review_Response_Days"] = (
    order_reviews_df["review_answer_timestamp"] -
    order_reviews_df["review_creation_date"]
).dt.total_seconds() / 86400

valid_review_response_df = order_reviews_df[
    order_reviews_df["Review_Response_Days"].notna()
].copy()

print("\nValid review response records:")
print(len(valid_review_response_df))

print("\nReview response time statistics (days):")
print(valid_review_response_df["Review_Response_Days"].describe())

print("\nAverage review response time:")
print(valid_review_response_df["Review_Response_Days"].mean())

print("\nMedian review response time:")
print(valid_review_response_df["Review_Response_Days"].median())

print("\nNegative review response durations:")
print(
    (valid_review_response_df["Review_Response_Days"] < 0).sum()
)


# 7. REVIEWS PER ORDER ANALYSIS

print("\n7. REVIEWS PER ORDER ANALYSIS")

reviews_per_order = (
    order_reviews_df.groupby("order_id")
    .size()
    .reset_index(name="Review_Count")
)

print("\nReviews per order distribution:")
print(reviews_per_order["Review_Count"].value_counts().sort_index())

print("\nOrders with one review:")
print((reviews_per_order["Review_Count"] == 1).sum())

print("\nOrders with multiple reviews:")
print((reviews_per_order["Review_Count"] > 1).sum())

print("\nMaximum reviews for one order:")
print(reviews_per_order["Review_Count"].max())

print("\nTotal unique orders reviewed:")
print(reviews_per_order["order_id"].nunique())


# 8. REVIEW SCORE BY ORDER STATUS

print("\n8. REVIEW SCORE BY ORDER STATUS")

review_order_status_df = order_reviews_df.merge(
    orders_df[["order_id", "order_status"]],
    on="order_id",
    how="left"
)

review_by_order_status = (
    review_order_status_df.groupby("order_status")
    .agg(
        Total_Reviews=("review_id", "count"),
        Average_Review_Score=("review_score", "mean"),
        Median_Review_Score=("review_score", "median")
    )
    .sort_values("Average_Review_Score", ascending=False)
    .reset_index()
)

print("\nReview analysis by order status:")
print(review_by_order_status.to_string(index=False))


# 9. REVIEW SCORE AND DELIVERY EXPERIENCE

print("\n9. REVIEW SCORE AND DELIVERY EXPERIENCE")

# Use the delivery analysis results already calculated above.
# valid_delivery_comparison contains delivered orders with
# valid actual and estimated delivery dates.

review_delivery_df = order_reviews_df.merge(
    valid_delivery_comparison[
        [
            "order_id",
            "Delivery_Days",
            "Delivery_Delay_Days",
            "Delivery_Status"
        ]
    ],
    on="order_id",
    how="inner"
)

review_delivery_analysis = (
    review_delivery_df.groupby("review_score")
    .agg(
        Total_Reviews=("review_id", "count"),
        Average_Delivery_Days=("Delivery_Days", "mean"),
        Average_Delivery_Delay_Days=("Delivery_Delay_Days", "mean")
    )
    .reset_index()
    .sort_values("review_score")
)

print("\nReview score and delivery experience:")
print(review_delivery_analysis.to_string(index=False))


# 10. REVIEW ANALYSIS VALIDATION

print("\n10. REVIEW ANALYSIS VALIDATION")

# Validation 1: Review record count.

print(
    "\nValidation 1 - Review record count:",
    len(order_reviews_df) == 99224
)

# Validation 2: Unique order count.

print(
    "Validation 2 - Unique orders reviewed:",
    order_reviews_df["order_id"].nunique() == 98673
)

# Validation 3: Review category totals.

print(
    "Validation 3 - Review category totals:",
    review_category_distribution.sum() == len(order_reviews_df)
)

# Validation 4: Review score totals.

print(
    "Validation 4 - Review score totals:",
    review_score_distribution.sum() == len(order_reviews_df)
)

# Validation 5: Reviews per order.

print(
    "Validation 5 - Reviews per order:",
    reviews_per_order["Review_Count"].sum() == len(order_reviews_df)
)


# 11. FINAL REVIEW ANALYSIS SUMMARY

print("\n11. FINAL REVIEW ANALYSIS SUMMARY")

print("Total review records:", len(order_reviews_df))

print("Unique orders reviewed:", order_reviews_df["order_id"].nunique())

print(
    "Average review score:",
    round(order_reviews_df["review_score"].mean(), 2)
)

print(
    "Reviews with comment messages:",
    order_reviews_df["review_comment_message"].notna().sum()
)

print(
    "Positive reviews:",
    (order_reviews_df["Review_Category"] == "Positive").sum()
)

print(
    "Negative reviews:",
    (order_reviews_df["Review_Category"] == "Negative").sum()
)

print("\nREVIEW ANALYSIS COMPLETED")



# ============================================================
# GEOGRAPHICAL ANALYSIS
# ============================================================

# 1. GEOGRAPHICAL DATASET OVERVIEW

print("\n" + "=" * 60)
print("GEOGRAPHICAL ANALYSIS")
print("=" * 60)

print("\n1. GEOGRAPHICAL DATASET OVERVIEW")

print("\nCustomer dataset shape:")
print(customers_df.shape)

print("\nSeller dataset shape:")
print(sellers_df.shape)

print("\nGeolocation dataset shape:")
print(geolocation_df.shape)

print("\nCustomer location columns:")
print(
    customers_df[
        [
            "customer_zip_code_prefix",
            "customer_city",
            "customer_state"
        ]
    ].head()
)

print("\nSeller location columns:")
print(
    sellers_df[
        [
            "seller_zip_code_prefix",
            "seller_city",
            "seller_state"
        ]
    ].head()
)

print("\nGeolocation dataset columns:")
print(geolocation_df.columns.tolist())


# 2. CUSTOMER DISTRIBUTION BY STATE

print("\n2. CUSTOMER DISTRIBUTION BY STATE")

customer_state_distribution = (
    customers_df.groupby("customer_state")
    .agg(
        Total_Customers=("customer_id", "count"),
        Unique_Customer_IDs=("customer_id", "nunique")
    )
    .sort_values("Total_Customers", ascending=False)
    .reset_index()
)

customer_state_distribution["Customer_Percentage"] = (
    customer_state_distribution["Total_Customers"] /
    customer_state_distribution["Total_Customers"].sum()
) * 100

print("\nCustomer distribution by state:")
print(customer_state_distribution.to_string(index=False))

print("\nState with the highest number of customers:")
print(customer_state_distribution.iloc[0])


# 3. CUSTOMER DISTRIBUTION BY CITY

print("\n3. CUSTOMER DISTRIBUTION BY CITY")

customer_city_distribution = (
    customers_df.groupby(
        ["customer_state", "customer_city"]
    )
    .agg(
        Total_Customers=("customer_id", "count")
    )
    .sort_values("Total_Customers", ascending=False)
    .reset_index()
)

print("\nTop 10 customer cities:")
print(customer_city_distribution.head(10).to_string(index=False))

print("\nTotal unique customer cities:")
print(customers_df["customer_city"].nunique())


# 4. CUSTOMER DISTRIBUTION BY ZIP CODE PREFIX

print("\n4. CUSTOMER DISTRIBUTION BY ZIP CODE PREFIX")

customer_zip_distribution = (
    customers_df.groupby("customer_zip_code_prefix")
    .agg(
        Total_Customers=("customer_id", "count"),
        Unique_Cities=("customer_city", "nunique"),
        States=("customer_state", "nunique")
    )
    .sort_values("Total_Customers", ascending=False)
    .reset_index()
)

print("\nTop 10 customer ZIP code prefixes:")
print(customer_zip_distribution.head(10).to_string(index=False))

print("\nTotal unique customer ZIP code prefixes:")
print(customers_df["customer_zip_code_prefix"].nunique())


# 5. SELLER DISTRIBUTION BY STATE

print("\n5. SELLER DISTRIBUTION BY STATE")

seller_state_distribution = (
    sellers_df.groupby("seller_state")
    .agg(
        Total_Sellers=("seller_id", "count"),
        Unique_Seller_IDs=("seller_id", "nunique")
    )
    .sort_values("Total_Sellers", ascending=False)
    .reset_index()
)

seller_state_distribution["Seller_Percentage"] = (
    seller_state_distribution["Total_Sellers"] /
    seller_state_distribution["Total_Sellers"].sum()
) * 100

print("\nSeller distribution by state:")
print(seller_state_distribution.to_string(index=False))

print("\nState with the highest number of sellers:")
print(seller_state_distribution.iloc[0])


# 6. SELLER DISTRIBUTION BY CITY

print("\n6. SELLER DISTRIBUTION BY CITY")

seller_city_distribution = (
    sellers_df.groupby(
        ["seller_state", "seller_city"]
    )
    .agg(
        Total_Sellers=("seller_id", "count")
    )
    .sort_values("Total_Sellers", ascending=False)
    .reset_index()
)

print("\nTop 10 seller cities:")
print(seller_city_distribution.head(10).to_string(index=False))

print("\nTotal unique seller cities:")
print(sellers_df["seller_city"].nunique())


# 7. SELLER DISTRIBUTION BY ZIP CODE PREFIX

print("\n7. SELLER DISTRIBUTION BY ZIP CODE PREFIX")

seller_zip_distribution = (
    sellers_df.groupby("seller_zip_code_prefix")
    .agg(
        Total_Sellers=("seller_id", "count"),
        Unique_Cities=("seller_city", "nunique"),
        States=("seller_state", "nunique")
    )
    .sort_values("Total_Sellers", ascending=False)
    .reset_index()
)

print("\nTop 10 seller ZIP code prefixes:")
print(seller_zip_distribution.head(10).to_string(index=False))

print("\nTotal unique seller ZIP code prefixes:")
print(sellers_df["seller_zip_code_prefix"].nunique())


# 8. CUSTOMER AND SELLER STATE COMPARISON

print("\n8. CUSTOMER AND SELLER STATE COMPARISON")

customer_seller_state_comparison = pd.merge(
    customer_state_distribution[
        ["customer_state", "Total_Customers"]
    ],
    seller_state_distribution[
        ["seller_state", "Total_Sellers"]
    ],
    left_on="customer_state",
    right_on="seller_state",
    how="outer"
)

customer_seller_state_comparison = (
    customer_seller_state_comparison
    .fillna(0)
)

customer_seller_state_comparison = (
    customer_seller_state_comparison
    .drop(columns=["seller_state"])
    .rename(columns={"customer_state": "State"})
    .sort_values("Total_Customers", ascending=False)
    .reset_index(drop=True)
)

print("\nCustomer and seller comparison by state:")
print(customer_seller_state_comparison.to_string(index=False))


# 9. CUSTOMER-SELLER GEOGRAPHICAL SALES ANALYSIS

print("\n9. CUSTOMER-SELLER GEOGRAPHICAL SALES ANALYSIS")

# Connect orders with their customers and order items with sellers.

customer_order_df = orders_df[
    ["order_id", "customer_id"]
].merge(
    customers_df[
        ["customer_id", "customer_state", "customer_city"]
    ],
    on="customer_id",
    how="left"
)

geographical_sales_df = order_items_df.merge(
    customer_order_df[
        ["order_id", "customer_state", "customer_city"]
    ],
    on="order_id",
    how="left"
)

geographical_sales_df = geographical_sales_df.merge(
    sellers_df[
        ["seller_id", "seller_state", "seller_city"]
    ],
    on="seller_id",
    how="left"
)

print("\nGeographical sales dataset shape:")
print(geographical_sales_df.shape)

print("\nMissing geographical values:")
print(
    geographical_sales_df[
        [
            "customer_state",
            "seller_state",
            "customer_city",
            "seller_city"
        ]
    ].isnull().sum()
)

# Analyse sales by customer state.

customer_state_sales = (
    geographical_sales_df.groupby("customer_state")
    .agg(
        Total_Items_Sold=("order_item_id", "count"),
        Unique_Orders=("order_id", "nunique"),
        Total_Sales=("price", "sum")
    )
    .sort_values("Total_Sales", ascending=False)
    .reset_index()
)

customer_state_sales["Sales_Percentage"] = (
    customer_state_sales["Total_Sales"] /
    customer_state_sales["Total_Sales"].sum()
) * 100

print("\nTop 10 customer states by sales value:")
print(customer_state_sales.head(10).to_string(index=False))

# Analyse sales by seller state.

seller_state_sales = (
    geographical_sales_df.groupby("seller_state")
    .agg(
        Total_Items_Sold=("order_item_id", "count"),
        Unique_Orders=("order_id", "nunique"),
        Total_Sales=("price", "sum")
    )
    .sort_values("Total_Sales", ascending=False)
    .reset_index()
)

seller_state_sales["Sales_Percentage"] = (
    seller_state_sales["Total_Sales"] /
    seller_state_sales["Total_Sales"].sum()
) * 100

print("\nTop 10 seller states by sales value:")
print(seller_state_sales.head(10).to_string(index=False))

# Compare customer and seller states for each order item.

geographical_sales_df["Sales_Within_State"] = (
    geographical_sales_df["customer_state"] ==
    geographical_sales_df["seller_state"]
)

print("\nSales within the same state:")
print(geographical_sales_df["Sales_Within_State"].value_counts())

print("\nSales within the same state percentage:")
print(
    geographical_sales_df["Sales_Within_State"]
    .value_counts(normalize=True) * 100
)

print("\nTotal sales value within the same state:")
print(
    geographical_sales_df.loc[
        geographical_sales_df["Sales_Within_State"],
        "price"
    ].sum()
)

print("\nTotal sales value across different states:")
print(
    geographical_sales_df.loc[
        ~geographical_sales_df["Sales_Within_State"],
        "price"
    ].sum()
)


# 10. GEOGRAPHICAL ANALYSIS VALIDATION AND FINAL SUMMARY

print("\n10. GEOGRAPHICAL ANALYSIS VALIDATION AND FINAL SUMMARY")

# Validation 1: Customer records preserved.

print(
    "\nValidation 1 - Customer record count:",
    customer_state_distribution["Total_Customers"].sum()
    == len(customers_df)
)

# Validation 2: Seller records preserved.

print(
    "Validation 2 - Seller record count:",
    seller_state_distribution["Total_Sellers"].sum()
    == len(sellers_df)
)

# Validation 3: Customer and seller comparison state coverage.

print(
    "Validation 3 - State comparison:",
    customer_seller_state_comparison["State"].nunique()
    == len(
        set(customers_df["customer_state"].dropna())
        | set(sellers_df["seller_state"].dropna())
    )
)

# Validation 4: Geographical sales merge preserves item records.

print(
    "Validation 4 - Geographical sales record count:",
    len(geographical_sales_df) == len(order_items_df)
)

# Validation 5: Geographical sales value matches original item sales.

print(
    "Validation 5 - Geographical sales value:",
    round(geographical_sales_df["price"].sum(), 2)
    == round(order_items_df["price"].sum(), 2)
)

# Validation 6: Same-state and different-state item records.

print(
    "Validation 6 - Same-state and different-state records:",
    geographical_sales_df["Sales_Within_State"].notna().all()
)

print("\nFINAL GEOGRAPHICAL ANALYSIS SUMMARY")

print("Total customers:", len(customers_df))

print("Total customer states:", customers_df["customer_state"].nunique())

print("Total customer cities:", customers_df["customer_city"].nunique())

print("Total sellers:", len(sellers_df))

print("Total seller states:", sellers_df["seller_state"].nunique())

print("Total seller cities:", sellers_df["seller_city"].nunique())

print(
    "Total geographical sales records:",
    len(geographical_sales_df)
)

print(
    "Total geographical item sales value:",
    round(geographical_sales_df["price"].sum(), 2)
)

print(
    "Highest customer sales state:",
    customer_state_sales.iloc[0]["customer_state"]
)

print(
    "Highest seller sales state:",
    seller_state_sales.iloc[0]["seller_state"]
)

print(
    "Same-state sales records:",
    geographical_sales_df["Sales_Within_State"].sum()
)

print("\nGEOGRAPHICAL ANALYSIS COMPLETED")
