
import pandas as pd

# 1. Load raw dataset
df = pd.read_csv(
    "data/urban_pulse_raw.csv",
    dtype={"incident_zip": "string"}
)

print("Raw records:", len(df))

# 2. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include=["object", "string"]).columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 3. Convert date columns
date_columns = [
    "created_date",
    "closed_date",
    "resolution_action_updated_date",
    "due_date"
]

for col in date_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# 4. Convert numeric columns safely
numeric_columns = [
    "incident_zip",
    "council_district",
    "x_coordinate_state_plane",
    "y_coordinate_state_plane",
    "latitude",
    "longitude",
    "bbl"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 5. Check duplicate request IDs
print("Duplicate unique keys:", df["unique_key"].duplicated().sum())

# 6. Create resolution duration in hours
df["resolution_hours"] = (
    df["closed_date"] - df["created_date"]
).dt.total_seconds() / 3600

# 7. Flag negative resolution durations
df["invalid_resolution_duration"] = (
    df["resolution_hours"] < 0
)

# Keep only valid non-negative durations
df.loc[
    df["invalid_resolution_duration"],
    "resolution_hours"
] = pd.NA

# 8. Create closure indicator
df["is_closed"] = df["closed_date"].notna().astype(int)

# 9. Create time-based features
df["created_year"] = df["created_date"].dt.year
df["created_month"] = df["created_date"].dt.month
df["created_month_name"] = df["created_date"].dt.month_name()
df["created_weekday"] = df["created_date"].dt.day_name()
df["created_hour"] = df["created_date"].dt.hour

# 10. Save cleaned dataset
df.to_csv("data/urban_pulse_cleaned.csv", index=False)

# 11. Display validation results
print("\n--- CLEANING SUMMARY ---")
print("Cleaned records:", len(df))
print("Total columns:", len(df.columns))
print("Missing created dates:", df["created_date"].isna().sum())
print("Missing closed dates:", df["closed_date"].isna().sum())
print("Invalid negative durations:", df["invalid_resolution_duration"].sum())
print("Closed requests:", df["is_closed"].sum())
print("Open requests:", (df["is_closed"] == 0).sum())
print("Valid resolution durations:", df["resolution_hours"].notna().sum())

print("\nCleaned dataset saved successfully.")
