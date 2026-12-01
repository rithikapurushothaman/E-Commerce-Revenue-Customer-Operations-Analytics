import pandas as pd
from pathlib import Path

# Locate the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the original dataset
DATA_DIR = PROJECT_DIR / "archive"

# Load the Orders dataset
orders = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

# Load the Geolocation dataset
geolocation_df = pd.read_csv(
    DATA_DIR / "olist_geolocation_dataset.csv"
)

# Select the timestamp columns we want to investigate
timestamp_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

# Identify missing values
missing_flags = orders[timestamp_columns].isna()

# Group missing values by order status and count them
missing_by_status = missing_flags.groupby(orders["order_status"]).sum()

# Count the total orders in each status
total_by_status = orders.groupby("order_status").size()

# Display the results
print("TOTAL ORDERS BY STATUS")
print(total_by_status)

print("\nMISSING TIMESTAMPS BY ORDER STATUS")
print(missing_by_status)

# Inspect individual orders with missing timestamps

# Select columns required for investigation
columns_to_inspect = [
    "order_id",
    "order_status",
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

# 1. Delivered orders missing approval timestamps
delivered_missing_approval = orders.loc[
    (orders["order_status"] == "delivered") &
    (orders["order_approved_at"].isna()),
    columns_to_inspect
]

print("\nDELIVERED ORDERS WITH MISSING APPROVAL TIMESTAMPS")
print(delivered_missing_approval)

# 2. Delivered orders missing carrier timestamps
delivered_missing_carrier = orders.loc[
    (orders["order_status"] == "delivered") &
    (orders["order_delivered_carrier_date"].isna()),
    columns_to_inspect
]

print("\nDELIVERED ORDERS WITH MISSING CARRIER DATES")
print(delivered_missing_carrier)

# 3. Delivered orders missing customer delivery timestamps
delivered_missing_customer = orders.loc[
    (orders["order_status"] == "delivered") &
    (orders["order_delivered_customer_date"].isna()),
    columns_to_inspect
]

print("\nDELIVERED ORDERS WITH MISSING CUSTOMER DELIVERY DATES")
print(delivered_missing_customer)

# 4. Cancelled orders missing approval timestamps
cancelled_missing_approval = orders.loc[
    (orders["order_status"] == "canceled") &
    (orders["order_approved_at"].isna()),
    columns_to_inspect
]

print("\nCANCELLED ORDERS WITH MISSING APPROVAL TIMESTAMPS")
print(cancelled_missing_approval)

# Display important timestamps for delivered orders
print("\nDETAILED TIMESTAMPS: DELIVERED ORDERS")

print("\n1. Missing approval timestamps:")
print(
    delivered_missing_approval[
        [
            "order_id",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)

print("\n2. Missing carrier dates:")
print(
    delivered_missing_carrier[
        [
            "order_id",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date"
        ]
    ].to_string(index=False)
)

print("\n3. Missing customer delivery dates:")
print(
    delivered_missing_customer[
        [
            "order_id",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)

# Investigate cancelled orders with missing approval timestamps

print("\nDETAILED INVESTIGATION: CANCELLED ORDERS")

print(
    cancelled_missing_approval[
        [
            "order_id",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        ]
    ].to_string(index=False)
)

# Verify missing timestamp patterns in cancelled orders

print("\nCANCELLED ORDERS - TIMESTAMP PATTERN VERIFICATION")

cancelled_timestamp_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

cancelled_missing_pattern = (
    cancelled_missing_approval[cancelled_timestamp_columns]
    .isna()
    .all(axis=1)
)

print(
    "\nCancelled orders with all three timestamps missing:",
    cancelled_missing_pattern.sum()
)

print(
    "Total cancelled orders missing approval timestamps:",
    len(cancelled_missing_approval)
)

# Investigate missing values in Products and Reviews datasets

# Load the Products dataset
products = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")

# Load the Reviews dataset
reviews = pd.read_csv(DATA_DIR / "olist_order_reviews_dataset.csv")


# PRODUCTS DATASET INVESTIGATION
print("\nPRODUCTS DATASET - MISSING VALUES")
print("-" * 60)

product_missing = products.isnull().sum()
product_missing = product_missing[product_missing > 0]

if product_missing.empty:
    print("No missing values")
else:
    print(product_missing)

print("\nTotal rows with missing product information:")
print(products.isnull().any(axis=1).sum())

print("\nSample product records with missing values:")
print(
    products[products.isnull().any(axis=1)]
    .head(10)
    .to_string(index=False)
)


# REVIEWS DATASET INVESTIGATION
print("\nREVIEWS DATASET - MISSING VALUES")
print("-" * 60)

review_missing = reviews.isnull().sum()
review_missing = review_missing[review_missing > 0]

if review_missing.empty:
    print("No missing values")
else:
    print(review_missing)

print("\nTotal rows with missing review information:")
print(reviews.isnull().any(axis=1).sum())

print("\nSample review records with missing values:")
print(
    reviews[reviews.isnull().any(axis=1)]
    .head(10)
    .to_string(index=False)
)

# Investigate missing timestamps by order status

print("\nINVESTIGATION: MISSING ORDER TIMESTAMPS BY STATUS")
print("-" * 60)

# Load the Orders dataset
orders_df = pd.read_csv(DATA_DIR / "olist_orders_dataset.csv")

# Identify timestamp columns
timestamp_columns = [
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date"
]

# Group orders by their status and count missing timestamps
missing_timestamps_by_status = (
    orders_df.groupby("order_status")[timestamp_columns]
    .apply(lambda group: group.isnull().sum())
)

# Count total orders in each status
orders_by_status = orders_df.groupby("order_status").size()

print("\nTotal orders by status:")
print(orders_by_status.to_string())

print("\nMissing timestamps by order status:")
print(missing_timestamps_by_status.to_string())

print("-" * 60)

# Investigate missing values in the products dataset

print("\nPRODUCT DATASET INVESTIGATION")
print("-" * 60)

products_df = pd.read_csv(DATA_DIR / "olist_products_dataset.csv")

# Count missing values in each column
product_missing = products_df.isnull().sum()

# Calculate missing-value percentages
product_missing_percentage = (
    product_missing / len(products_df)
) * 100

# Display columns containing missing values
product_missing_report = pd.DataFrame({
    "Missing Values": product_missing,
    "Missing Percentage": product_missing_percentage
})

product_missing_report = product_missing_report[
    product_missing_report["Missing Values"] > 0
]

print("\nMissing value report:")
print(product_missing_report)

# Display sample records with missing product information
print("\nSample products with missing values:")

print(
    products_df[
        products_df.isnull().any(axis=1)
    ].head(10).to_string(index=False)
)

# Investigate products with missing category information
print("\nPRODUCTS WITH MISSING CATEGORY INFORMATION")

missing_category_products = products_df.loc[
    products_df["product_category_name"].isnull(),
    ["product_id", "product_category_name",
     "product_name_lenght", "product_description_lenght",
     "product_photos_qty"]
]

print(missing_category_products.head(10).to_string(index=False))

print(
    "\nTotal products with missing category:",
    len(missing_category_products)
)


# Investigate products with missing physical dimensions
print("\nPRODUCTS WITH MISSING PHYSICAL DIMENSIONS")

missing_dimension_products = products_df.loc[
    products_df[
        ["product_weight_g", "product_length_cm",
         "product_height_cm", "product_width_cm"]
    ].isnull().any(axis=1)
]

print(
    missing_dimension_products[
        ["product_id", "product_weight_g",
         "product_length_cm", "product_height_cm",
         "product_width_cm"]
    ].to_string(index=False)
)

print(
    "\nTotal products with missing dimensions:",
    len(missing_dimension_products)
)


# Investigate missing-value patterns in product records

print("\nMISSING VALUE PATTERN IN PRODUCTS")

# Count the number of missing columns in each product row
product_missing_pattern = products_df.isnull().sum(axis=1)

print("\nNumber of missing columns per product:")
print(product_missing_pattern.value_counts().sort_index())

# Check whether the four product information columns
# are missing together in the same records

product_info_columns = [
    "product_category_name",
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty"
]

print("\nRows with all four product information fields missing:")
print(
    products_df[product_info_columns]
    .isnull()
    .all(axis=1)
    .sum()
)

# Check rows with missing physical dimensions

physical_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

print("\nRows with missing physical information:")
print(
    products_df[physical_columns]
    .isnull()
    .any(axis=1)
    .sum()
)

# GEOLOCATION DATASET - DUPLICATE INVESTIGATION
# =============================================

print("\nGEOLOCATION DATASET - DUPLICATE INVESTIGATION")
print("-" * 60)

# Total number of geolocation records
print("\nTotal geolocation records:", len(geolocation_df))

# Count exact duplicate rows
print(
    "Total exact duplicate rows:",
    geolocation_df.duplicated().sum()
)

# Count unique postal-code prefixes
print(
    "Unique postal-code prefixes:",
    geolocation_df["geolocation_zip_code_prefix"].nunique()
)

# Count repeated postal-code prefixes
print(
    "Rows with repeated postal-code prefixes:",
    geolocation_df["geolocation_zip_code_prefix"].duplicated().sum()
)

# Investigate different coordinates within postal-code prefixes

print("\nGEOLOCATION COORDINATE INVESTIGATION")
print("-" * 60)

# Keep unique combinations of postal code and coordinates
unique_coordinate_pairs = geolocation_df[
    [
        "geolocation_zip_code_prefix",
        "geolocation_lat",
        "geolocation_lng"
    ]
].drop_duplicates()

# Count unique coordinate combinations for each postal prefix
coordinate_counts = unique_coordinate_pairs.groupby(
    "geolocation_zip_code_prefix"
).size()

# Count prefixes having multiple coordinate combinations
multiple_coordinate_prefixes = coordinate_counts[
    coordinate_counts > 1
]

print(
    "\nPostal prefixes with multiple coordinate combinations:",
    len(multiple_coordinate_prefixes)
)

# Display the first 10 examples
print("\nFirst 10 postal prefixes with multiple coordinates:")
print(multiple_coordinate_prefixes.head(10))

# Inspect actual coordinates for selected postal prefixes

print("\nSAMPLE COORDINATE RECORDS")
print("-" * 60)

# Select the first three postal prefixes with multiple coordinates
sample_prefixes = multiple_coordinate_prefixes.head(3).index

# Display their different coordinate combinations
sample_coordinates = unique_coordinate_pairs[
    unique_coordinate_pairs["geolocation_zip_code_prefix"].isin(
        sample_prefixes
    )
].sort_values("geolocation_zip_code_prefix")

print(sample_coordinates.to_string(index=False))

# Investigate exact duplicate rows by postal-code prefix

print("\nEXACT DUPLICATE INVESTIGATION BY POSTAL PREFIX")
print("-" * 60)

# Identify exact duplicate records
exact_duplicates = geolocation_df[
    geolocation_df.duplicated()
]

# Count exact duplicate records for each postal prefix
duplicate_counts = exact_duplicates.groupby(
    "geolocation_zip_code_prefix"
).size()

# Display the 10 postal prefixes with the most exact duplicates
print("\nTop 10 postal prefixes with exact duplicates:")
print(
    duplicate_counts
    .sort_values(ascending=False)
    .head(10)
)
print(sample_coordinates.to_string(index=False))

# Display sample exact duplicate records

print("\nSAMPLE EXACT DUPLICATE RECORDS")
print("-" * 60)

print(exact_duplicates.head(10).to_string(index=False))

# Remove exact duplicate records

geolocation_cleaned = geolocation_df.drop_duplicates().copy()

print("\nGEOLOCATION DATASET AFTER REMOVING EXACT DUPLICATES")
print("-" * 60)

print("Original records:", len(geolocation_df))
print("Records after removing duplicates:", len(geolocation_cleaned))
print("Remaining exact duplicates:", geolocation_cleaned.duplicated().sum())

# ORDERS DATASET - DATE CONVERSION
# =================================

print("\nORDERS DATASET - DATE CONVERSION")
print("-" * 60)

# Create a separate copy of the original Orders dataset
orders_cleaned = orders.copy()

# Identify all date and timestamp columns
date_columns = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date"
]

# Convert each date column into datetime format
for column in date_columns:

    converted_dates = pd.to_datetime(
        orders_cleaned[column],
        errors="coerce"
    )

    # Identify values that failed conversion
    conversion_failures = (
        orders_cleaned[column].notna() &
        converted_dates.isna()
    ).sum()

    # Update the column with converted datetime values
    orders_cleaned[column] = converted_dates

    print(
        f"\n{column} - Conversion failures:",
        conversion_failures
    )

# Display the updated data types
print("\nDATA TYPES AFTER DATE CONVERSION")
print(orders_cleaned[date_columns].dtypes)

# ORDERS DATASET - CHRONOLOGICAL VALIDATION
# =========================================

print("\nORDERS DATASET - CHRONOLOGICAL VALIDATION")
print("-" * 60)

# 1. Check purchase timestamp against approval timestamp

purchase_approval_compared = (
    orders_cleaned["order_purchase_timestamp"].notna() &
    orders_cleaned["order_approved_at"].notna()
)

purchase_after_approval = (
    purchase_approval_compared &
    (
        orders_cleaned["order_purchase_timestamp"] >
        orders_cleaned["order_approved_at"]
    )
)

# 2. Check approval timestamp against carrier handover

approval_carrier_compared = (
    orders_cleaned["order_approved_at"].notna() &
    orders_cleaned["order_delivered_carrier_date"].notna()
)

approval_after_carrier = (
    approval_carrier_compared &
    (
        orders_cleaned["order_approved_at"] >
        orders_cleaned["order_delivered_carrier_date"]
    )
)

# 3. Check carrier handover against customer delivery

carrier_delivery_compared = (
    orders_cleaned["order_delivered_carrier_date"].notna() &
    orders_cleaned["order_delivered_customer_date"].notna()
)

carrier_after_delivery = (
    carrier_delivery_compared &
    (
        orders_cleaned["order_delivered_carrier_date"] >
        orders_cleaned["order_delivered_customer_date"]
    )
)

# Display comparison counts and chronological violations

print("\nPURCHASE vs APPROVAL")
print("Orders compared:", purchase_approval_compared.sum())
print("Purchase after approval:", purchase_after_approval.sum())

print("\nAPPROVAL vs CARRIER HANDOVER")
print("Orders compared:", approval_carrier_compared.sum())
print("Approval after carrier handover:", approval_after_carrier.sum())

print("\nCARRIER HANDOVER vs CUSTOMER DELIVERY")
print("Orders compared:", carrier_delivery_compared.sum())
print("Carrier handover after delivery:", carrier_after_delivery.sum())

# INVESTIGATE CHRONOLOGICAL VIOLATIONS
# ===================================

print("\nINVESTIGATION: CHRONOLOGICAL VIOLATIONS")
print("-" * 60)

# 1. Inspect orders where approval happened after carrier handover

print("\nAPPROVAL AFTER CARRIER HANDOVER")

approval_carrier_issues = orders_cleaned.loc[
    approval_after_carrier,
    [
        "order_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]
]

print("Number of affected orders:", len(approval_carrier_issues))
print(approval_carrier_issues.head(10).to_string(index=False))


# 2. Inspect orders where carrier handover happened after customer delivery

print("\nCARRIER HANDOVER AFTER CUSTOMER DELIVERY")

carrier_delivery_issues = orders_cleaned.loc[
    carrier_after_delivery,
    [
        "order_id",
        "order_status",
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date"
    ]
]

print("Number of affected orders:", len(carrier_delivery_issues))
print(carrier_delivery_issues.to_string(index=False))

# SUMMARY OF CHRONOLOGICAL VIOLATIONS
# ===================================

print("\nSUMMARY OF CHRONOLOGICAL VIOLATIONS")
print("-" * 60)

# Count orders appearing in both violation groups
overlapping_orders = approval_carrier_issues.index.intersection(
    carrier_delivery_issues.index
)

# Count unique orders with at least one chronological violation
unique_affected_orders = (
    approval_carrier_issues.index
    .union(carrier_delivery_issues.index)
)

print(
    "Approval after carrier handover:",
    len(approval_carrier_issues)
)

print(
    "Carrier handover after delivery:",
    len(carrier_delivery_issues)
)

print(
    "Orders appearing in both groups:",
    len(overlapping_orders)
)

print(
    "Total unique orders affected:",
    len(unique_affected_orders)
)


# REVIEWS DATASET - DATE CONVERSION
# =================================

print("\nREVIEWS DATASET - DATE CONVERSION")
print("-" * 60)

# Create a separate copy of the original Reviews dataset
reviews_cleaned = reviews.copy()

# Identify review date columns
review_date_columns = [
    "review_creation_date",
    "review_answer_timestamp"
]

# Convert each date column into datetime format
for column in review_date_columns:

    converted_dates = pd.to_datetime(
        reviews_cleaned[column],
        errors="coerce"
    )

    # Identify values that failed conversion
    conversion_failures = (
        reviews_cleaned[column].notna() &
        converted_dates.isna()
    ).sum()

    # Update the column with converted datetime values
    reviews_cleaned[column] = converted_dates

    print(
        f"\n{column} - Conversion failures:",
        conversion_failures
    )

# Display the updated data types
print("\nDATA TYPES AFTER DATE CONVERSION")
print(reviews_cleaned[review_date_columns].dtypes)

# REVIEWS DATASET - CHRONOLOGICAL VALIDATION
# ==========================================

print("\nREVIEWS DATASET - CHRONOLOGICAL VALIDATION")
print("-" * 60)

# Compare only rows where both review timestamps are available
review_dates_compared = (
    reviews_cleaned["review_creation_date"].notna() &
    reviews_cleaned["review_answer_timestamp"].notna()
)

# Identify reviews answered before their creation date
answer_before_creation = (
    review_dates_compared &
    (
        reviews_cleaned["review_answer_timestamp"] <
        reviews_cleaned["review_creation_date"]
    )
)

print("\nREVIEW CREATION vs REVIEW ANSWER")
print("Reviews compared:", review_dates_compared.sum())
print("Answer timestamp before creation:", answer_before_creation.sum())


# PRODUCTS DATASET - DATA QUALITY VALIDATION
# ==========================================

print("\nPRODUCTS DATASET - DATA QUALITY VALIDATION")
print("-" * 60)

# 1. Check duplicate product IDs

duplicate_product_ids = products_df["product_id"].duplicated().sum()

print("\nDuplicate product IDs:", duplicate_product_ids)


# 2. Identify numeric columns

numeric_columns = products_df.select_dtypes(
    include="number"
).columns

print("\nNumeric columns:")
print(numeric_columns.tolist())


# 3. Check negative values in numeric columns

negative_values = (
    products_df[numeric_columns] < 0
).sum()

print("\nNegative values in numeric columns:")
print(negative_values[negative_values > 0])


# 4. Check zero values in numeric columns

zero_values = (
    products_df[numeric_columns] == 0
).sum()

print("\nZero values in numeric columns:")
print(zero_values[zero_values > 0])


# INVESTIGATE PRODUCTS WITH ZERO WEIGHT
# =====================================

print("\nPRODUCTS WITH ZERO WEIGHT")
print("-" * 60)

zero_weight_products = products_df.loc[
    products_df["product_weight_g"] == 0,
    [
        "product_id",
        "product_category_name",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
]

print("Number of products with zero weight:", len(zero_weight_products))

print("\nProduct records:")
print(zero_weight_products.to_string(index=False))

# Check whether zero-weight products also have missing dimensions

print("\nMissing physical dimensions among zero-weight products:")

print(
    zero_weight_products[
        [
            "product_length_cm",
            "product_height_cm",
            "product_width_cm"
        ]
    ].isnull().any(axis=1).sum()
)

# INVESTIGATE ZERO PRODUCT DIMENSIONS
# ===================================

print("\nZERO VALUES IN PRODUCT DIMENSIONS")
print("-" * 60)

dimension_columns = [
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

zero_dimensions = (
    products_df[dimension_columns] == 0
).sum()

print("\nZero values in each dimension:")
print(zero_dimensions[zero_dimensions > 0])

# PRODUCT DIMENSION SUMMARY
# =========================

print("\nPRODUCT DIMENSION SUMMARY")
print("-" * 60)

dimension_columns = [
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

print("\nDescriptive statistics:")
print(products_df[dimension_columns].describe())

# PRODUCT WEIGHT SUMMARY
# ======================

print("\nPRODUCT WEIGHT SUMMARY")
print("-" * 60)

print("\nDescriptive statistics:")
print(products_df["product_weight_g"].describe())

# PRODUCT WEIGHT SUMMARY
# ======================

print("\nPRODUCT WEIGHT SUMMARY")
print("-" * 60)

print("\nDescriptive statistics:")
print(products_df["product_weight_g"].describe())

# PRODUCT WEIGHT AND DIMENSION DISTRIBUTION
# ==========================================

print("\nPRODUCT WEIGHT AND DIMENSION DISTRIBUTION")
print("-" * 60)

# Identify product weight and dimension columns
distribution_columns = [
    "product_weight_g",
    "product_length_cm",
    "product_height_cm",
    "product_width_cm"
]

# Calculate the 95th and 99th percentiles
print("\n95th Percentile:")
print(products_df[distribution_columns].quantile(0.95))

print("\n99th Percentile:")
print(products_df[distribution_columns].quantile(0.99))

# INVESTIGATE PRODUCTS ABOVE THE 99TH PERCENTILE
# ===============================================

print("\nPRODUCTS ABOVE THE 99TH PERCENTILE")
print("-" * 60)

# Calculate the 99th percentile thresholds
percentile_99 = products_df[distribution_columns].quantile(0.99)

# Identify products exceeding at least one threshold
high_value_products = products_df.loc[
    (products_df[distribution_columns] > percentile_99).any(axis=1),
    [
        "product_id",
        "product_weight_g",
        "product_length_cm",
        "product_height_cm",
        "product_width_cm"
    ]
]

print("\nNumber of products above at least one 99th percentile threshold:")
print(len(high_value_products))

print("\nSample product records:")
print(high_value_products.head(20).to_string(index=False))

# BREAKDOWN OF PRODUCTS ABOVE 99TH PERCENTILE
# ============================================

print("\n99TH PERCENTILE THRESHOLD BREAKDOWN")
print("-" * 60)

# Check which products exceed each measurement threshold
exceed_weight = products_df["product_weight_g"] > percentile_99["product_weight_g"]
exceed_length = products_df["product_length_cm"] > percentile_99["product_length_cm"]
exceed_height = products_df["product_height_cm"] > percentile_99["product_height_cm"]
exceed_width = products_df["product_width_cm"] > percentile_99["product_width_cm"]

# Count products exceeding each threshold
print("\nProducts exceeding individual thresholds:")
print("Weight:", exceed_weight.sum())
print("Length:", exceed_length.sum())
print("Height:", exceed_height.sum())
print("Width:", exceed_width.sum())

# Count how many thresholds each product exceeds
threshold_count = (
    products_df[distribution_columns] > percentile_99
).sum(axis=1)

print("\nNumber of thresholds exceeded by products:")
print(threshold_count.value_counts().sort_index())

# INVESTIGATE HIGH-VALUE PRODUCTS BY CATEGORY
# ============================================

print("\nHIGH-VALUE PRODUCTS BY CATEGORY")
print("-" * 60)

# Add product category information to the identified products
high_value_category = high_value_products.merge(
    products_df[["product_id", "product_category_name"]],
    on="product_id",
    how="left"
)

# Count high-value products in each category
print("\nTop 15 categories with high-value products:")

print(
    high_value_category["product_category_name"]
    .value_counts()
    .head(15)
)

# COMPARE HIGH-VALUE PRODUCTS WITH CATEGORY SIZE
# ===============================================

print("\nHIGH-VALUE PRODUCT CATEGORY COMPARISON")
print("-" * 60)

# Count all products in each category
total_by_category = (
    products_df["product_category_name"]
    .value_counts()
)

# Count high-value products in each category
high_value_by_category = (
    high_value_category["product_category_name"]
    .value_counts()
)

# Combine both counts into one table
category_comparison = pd.DataFrame({
    "Total Products": total_by_category,
    "High-Value Products": high_value_by_category
}).fillna(0)

# Calculate the percentage of high-value products
category_comparison["High-Value Percentage"] = (
    category_comparison["High-Value Products"] /
    category_comparison["Total Products"]
) * 100

# Display categories with the highest percentages
print("\nTop 15 categories by high-value product percentage:")

print(
    category_comparison
    .sort_values("High-Value Percentage", ascending=False)
    .head(15)
)

# PRODUCT CATEGORY AND METADATA VALIDATION
# =========================================

print("\nPRODUCT CATEGORY AND METADATA VALIDATION")
print("-" * 60)

# 1. Check for blank product category labels

category_values = products_df["product_category_name"].astype("string")

blank_categories = category_values.str.strip().eq("").sum()

print("\nBlank category labels:", blank_categories)


# 2. Check for leading or trailing spaces in category labels

padded_categories = (
    category_values.notna() &
    category_values.ne(category_values.str.strip())
)

print(
    "Category labels with extra spaces:",
    padded_categories.sum()
)


# 3. Check whether metadata columns contain fractional values

metadata_columns = [
    "product_name_lenght",
    "product_description_lenght",
    "product_photos_qty"
]

print("\nFractional values in metadata columns:")

for column in metadata_columns:

    non_missing_values = products_df[column].dropna()

    fractional_count = (
        non_missing_values % 1 != 0
    ).sum()

    print(f"{column}: {fractional_count}")

# REMAINING DATASETS - QUALITY INSPECTION
# =======================================

print("\nREMAINING DATASETS - QUALITY INSPECTION")
print("-" * 60)

# Load the datasets that still need inspection

customers_df = pd.read_csv(DATA_DIR / "olist_customers_dataset.csv")
order_items_df = pd.read_csv(DATA_DIR / "olist_order_items_dataset.csv")
payments_df = pd.read_csv(DATA_DIR / "olist_order_payments_dataset.csv")
sellers_df = pd.read_csv(DATA_DIR / "olist_sellers_dataset.csv")
category_translation_df = pd.read_csv(
    DATA_DIR / "product_category_name_translation.csv"
)

# Store the datasets in a dictionary for inspection

remaining_datasets = {
    "Customers": customers_df,
    "Order Items": order_items_df,
    "Order Payments": payments_df,
    "Sellers": sellers_df,
    "Category Translation": category_translation_df
}

# Inspect missing values and exact duplicate rows

for dataset_name, df in remaining_datasets.items():

    print(f"\n{dataset_name}")
    print("-" * 40)

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nMissing values:")
    print(df.isnull().sum()[df.isnull().sum() > 0])

    print("\nExact duplicate rows:", df.duplicated().sum())

# REMAINING DATASETS - ID AND VALUE VALIDATION
# ============================================

print("\nREMAINING DATASETS - ID AND VALUE VALIDATION")
print("-" * 60)


# 1. CUSTOMERS DATASET

print("\nCUSTOMERS DATASET")

print(
    "Duplicate customer IDs:",
    customers_df["customer_id"].duplicated().sum()
)

print(
    "Duplicate customer unique IDs:",
    customers_df["customer_unique_id"].duplicated().sum()
)


# 2. ORDER ITEMS DATASET

print("\nORDER ITEMS DATASET")

print(
    "Duplicate order-item combinations:",
    order_items_df.duplicated(
        subset=["order_id", "order_item_id"]
    ).sum()
)

print("\nNegative values:")

print(
    order_items_df[
        ["price", "freight_value"]
    ].lt(0).sum()
)

print("\nZero values:")

print(
    order_items_df[
        ["price", "freight_value"]
    ].eq(0).sum()
)


# 3. ORDER PAYMENTS DATASET

print("\nORDER PAYMENTS DATASET")

print(
    "Negative payment values:",
    (payments_df["payment_value"] < 0).sum()
)

print(
    "Zero payment values:",
    (payments_df["payment_value"] == 0).sum()
)

print("\nPayment type counts:")

print(payments_df["payment_type"].value_counts())


# 4. SELLERS DATASET

print("\nSELLERS DATASET")

print(
    "Duplicate seller IDs:",
    sellers_df["seller_id"].duplicated().sum()
)


# 5. CATEGORY TRANSLATION DATASET

print("\nCATEGORY TRANSLATION DATASET")

print(
    "Duplicate Portuguese category names:",
    category_translation_df[
        "product_category_name"
    ].duplicated().sum()
)

print(
    "Duplicate English category names:",
    category_translation_df[
        "product_category_name_english"
    ].duplicated().sum()
)

# INVESTIGATE ZERO FREIGHT VALUES
# ===============================

print("\nINVESTIGATION: ZERO FREIGHT VALUES")
print("-" * 60)

# Identify order items with zero freight value

zero_freight_items = order_items_df.loc[
    order_items_df["freight_value"] == 0
]

print(
    "\nNumber of order items with zero freight:",
    len(zero_freight_items)
)

print("\nSample records:")
print(zero_freight_items.head(10).to_string(index=False))

# Check the number of unique orders affected

print(
    "\nUnique orders with zero freight:",
    zero_freight_items["order_id"].nunique()
)

# Check the number of unique sellers affected

print(
    "Unique sellers with zero freight:",
    zero_freight_items["seller_id"].nunique()
)

# INVESTIGATE ZERO PAYMENT VALUES
# ================================

print("\nINVESTIGATION: ZERO PAYMENT VALUES")
print("-" * 60)

# Identify payment records with zero payment value

zero_payment_records = payments_df.loc[
    payments_df["payment_value"] == 0
]

print(
    "\nNumber of zero payment records:",
    len(zero_payment_records)
)

print("\nZero payment records:")
print(zero_payment_records.to_string(index=False))

# Check the number of unique orders affected

print(
    "\nUnique orders with zero payment:",
    zero_payment_records["order_id"].nunique()
)

# Check the payment types involved

print("\nPayment types with zero payment:")
print(zero_payment_records["payment_type"].value_counts())

# INVESTIGATE UNDEFINED PAYMENT TYPES
# ====================================

print("\nINVESTIGATION: UNDEFINED PAYMENT TYPES")
print("-" * 60)

# Identify payment records with undefined payment type

undefined_payment_records = payments_df.loc[
    payments_df["payment_type"] == "not_defined"
]

print(
    "\nNumber of undefined payment records:",
    len(undefined_payment_records)
)

print("\nUndefined payment records:")
print(undefined_payment_records.to_string(index=False))

# Check unique orders affected

print(
    "\nUnique orders with undefined payment type:",
    undefined_payment_records["order_id"].nunique()
)

# Check whether all undefined payment records have zero value

print(
    "\nPayment values in undefined payment records:"
)

print(
    undefined_payment_records["payment_value"].value_counts()
)


# ZERO FREIGHT VALUE - SELLER ANALYSIS
# ====================================

print("\nZERO FREIGHT VALUE - SELLER ANALYSIS")
print("-" * 60)

# Count zero-freight items and unique orders for each seller

zero_freight_by_seller = (
    zero_freight_items
    .groupby("seller_id")
    .agg(
        Zero_Freight_Items=("order_id", "size"),
        Unique_Orders=("order_id", "nunique")
    )
)

# Count all order items handled by each seller

total_items_by_seller = (
    order_items_df
    .groupby("seller_id")
    .size()
    .rename("Total_Order_Items")
)

# Combine zero-freight counts with total item counts

seller_freight_analysis = (
    zero_freight_by_seller
    .join(total_items_by_seller)
)

# Calculate the percentage of each seller's items with zero freight

seller_freight_analysis["Zero_Freight_Percentage"] = (
    seller_freight_analysis["Zero_Freight_Items"] /
    seller_freight_analysis["Total_Order_Items"]
) * 100

# Display sellers with the highest zero-freight item counts

seller_freight_analysis = (
    seller_freight_analysis
    .sort_values("Zero_Freight_Items", ascending=False)
)

print("\nZero-freight analysis by seller:")
print(seller_freight_analysis.to_string())

print(
    "\nTotal zero-freight items:",
    seller_freight_analysis["Zero_Freight_Items"].sum()
)

print(
    "Number of sellers affected:",
    len(seller_freight_analysis)
)


# FINAL DATA CLEANING AND DATASET EXPORT
# ======================================

print("\nFINAL DATA CLEANING AND DATASET EXPORT")
print("-" * 60)


# 1. CREATE SEPARATE CLEANED COPIES

customers_cleaned = customers_df.copy()

# Geolocation has already had exact duplicate rows removed
# in the earlier investigation section

order_items_cleaned = order_items_df.copy()

payments_cleaned = payments_df.copy()

# Orders and Reviews already have converted timestamps
# in their respective cleaned DataFrames

products_cleaned = products_df.copy()

sellers_cleaned = sellers_df.copy()

category_translation_cleaned = category_translation_df.copy()


# 2. COLLECT ALL NINE CLEANED DATASETS

cleaned_datasets = {
    "olist_customers_dataset.csv": customers_cleaned,
    "olist_geolocation_dataset.csv": geolocation_cleaned,
    "olist_order_items_dataset.csv": order_items_cleaned,
    "olist_order_payments_dataset.csv": payments_cleaned,
    "olist_order_reviews_dataset.csv": reviews_cleaned,
    "olist_orders_dataset.csv": orders_cleaned,
    "olist_products_dataset.csv": products_cleaned,
    "olist_sellers_dataset.csv": sellers_cleaned,
    "product_category_name_translation.csv": category_translation_cleaned
}


# 3. CREATE THE CLEANED DATA FOLDER

CLEANED_DIR = PROJECT_DIR / "cleaned_data"

CLEANED_DIR.mkdir(parents=True, exist_ok=True)


# 4. SAVE ALL CLEANED DATASETS

print("\nSAVING CLEANED DATASETS")

for filename, df in cleaned_datasets.items():

    output_path = CLEANED_DIR / filename

    df.to_csv(output_path, index=False)

    print(
        f"{filename} saved | Rows: {len(df)} | Columns: {len(df.columns)}"
    )


# 5. FINAL CLEANING SUMMARY

print("\nFINAL CLEANING SUMMARY")
print("-" * 60)

for filename, df in cleaned_datasets.items():

    print(f"\nDataset: {filename}")
    print("Rows:", len(df))
    print("Columns:", len(df.columns))
    print("Missing values:", df.isnull().sum().sum())
    print("Exact duplicate rows:", df.duplicated().sum())


print("\nALL NINE CLEANED DATASETS HAVE BEEN EXPORTED.")
print("Output folder:", CLEANED_DIR)

# EXPORTED DATASET VERIFICATION
# =============================

print("\nEXPORTED DATASET VERIFICATION")
print("-" * 60)

verification_passed = True

for filename, original_df in cleaned_datasets.items():

    file_path = CLEANED_DIR / filename

    # Check whether the exported file exists
    if not file_path.exists():
        print(f"\nFAILED: {filename} not found")
        verification_passed = False
        continue

    # Read the exported CSV file
    exported_df = pd.read_csv(file_path)

    # Compare original and exported dimensions
    rows_match = len(original_df) == len(exported_df)
    columns_match = len(original_df.columns) == len(exported_df.columns)

    # Check exact duplicate rows
    duplicate_count = exported_df.duplicated().sum()

    print(f"\nDataset: {filename}")
    print("File exists: Yes")
    print("Rows match:", rows_match)
    print("Columns match:", columns_match)
    print("Exact duplicate rows:", duplicate_count)

    if not rows_match or not columns_match:
        verification_passed = False

    if duplicate_count > 0:
        verification_passed = False


# Verify date columns after reloading the CSV files

print("\nDATE COLUMN VERIFICATION")
print("-" * 60)

orders_exported = pd.read_csv(
    CLEANED_DIR / "olist_orders_dataset.csv",
    parse_dates=[
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date"
    ]
)

reviews_exported = pd.read_csv(
    CLEANED_DIR / "olist_order_reviews_dataset.csv",
    parse_dates=[
        "review_creation_date",
        "review_answer_timestamp"
    ]
)

print("\nOrders date columns:")
print(orders_exported.dtypes)

print("\nReviews date columns:")
print(reviews_exported.dtypes)


if verification_passed:
    print("\nALL DATASET EXPORT CHECKS PASSED.")
else:
    print("\nSOME DATASET EXPORT CHECKS FAILED. REVIEW THE OUTPUT.")

