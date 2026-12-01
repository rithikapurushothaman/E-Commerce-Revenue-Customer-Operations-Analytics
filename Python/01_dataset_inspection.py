
import pandas as pd
from pathlib import Path

# Locate the main project folder
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Locate the folder containing the CSV datasets
DATA_DIR = PROJECT_DIR / "archive"

print("Dataset folder:", DATA_DIR)

# Find all CSV files
csv_files = sorted(DATA_DIR.glob("*.csv"))

# Display all CSV files
print("\nCSV files found:")

for file in csv_files:
    print(file.name)

# Display total number of CSV files
print("\nTotal CSV files:", len(csv_files))

# Inspect the structure and quality of each dataset
print("\nDATASET STRUCTURE AND QUALITY INSPECTION")
print("-" * 60)

for file in csv_files:

    # Load the CSV file into a DataFrame
    df = pd.read_csv(file)

    # Get the number of rows and columns
    rows, columns = df.shape

    print(f"\nDataset: {file.name}")

    # Display dataset dimensions
    print(f"Rows: {rows}")
    print(f"Columns: {columns}")

    # Display column names
    print("\nColumn names:")
    print(df.columns.tolist())

    # Check missing values
    print("\nMissing values:")
    missing_values = df.isnull().sum()
    missing_values = missing_values[missing_values > 0]

    if missing_values.empty:
        print("No missing values")
    else:
        print(missing_values)

    # Check duplicate rows
    print("\nDuplicate rows:", df.duplicated().sum())

    # Display column data types
    print("\nColumn data types:")
    print(df.dtypes)

    print("-" * 60)