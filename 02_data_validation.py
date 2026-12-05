
import pandas as pd

# Load raw dataset
df = pd.read_csv("data/urban_pulse_raw.csv")

# 1. Dataset shape
print("\n--- DATASET OVERVIEW ---")
print("Total Records:", df.shape[0])
print("Total Columns:", df.shape[1])

# 2. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 3. First five records
print("\n--- FIRST FIVE RECORDS ---")
print(df.head())

# 4. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 5. Duplicate records
print("\n--- DUPLICATE RECORDS ---")
print("Duplicate Rows:", df.duplicated().sum())

# 6. Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 7. Created date range
df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

print("\n--- DATE RANGE ---")
print("Earliest Date:", df["created_date"].min())
print("Latest Date:", df["created_date"].max())
