import pandas as pd

# Load feature-engineered dataset
df = pd.read_csv(
    "data/urban_pulse_feature_engineered.csv",
    low_memory=False
)

# Display column names and data types
print("Total records:", len(df))
print("Total columns:", len(df.columns))

print("\n--- COLUMN NAMES AND DATA TYPES ---")

for column in df.columns:
    print(column, ":", df[column].dtype)