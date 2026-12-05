
import pandas as pd

# 1. Load cleaned dataset
df = pd.read_csv(
    "data/urban_pulse_cleaned.csv",
    parse_dates=[
        "created_date",
        "closed_date",
        "resolution_action_updated_date",
        "due_date"
    ]
)

print("Original records:", len(df))
print("Original columns:", len(df.columns))

# 2. Create resolution duration in days
df["resolution_days"] = df["resolution_hours"] / 24

# 3. Create 72-hour delay indicator
# Keep open and invalid-duration records as missing
df["is_over_72_hours"] = pd.Series(
    pd.NA, index=df.index, dtype="Int64"
)

valid_duration = df["resolution_hours"].notna()

df.loc[valid_duration, "is_over_72_hours"] = (
    df.loc[valid_duration, "resolution_hours"] > 72
).astype("int64")

# 4. Extract date without time
df["created_date_only"] = df["created_date"].dt.normalize()

# 5. Validate dates
negative_date_records = (
    df["closed_date"].notna() &
    df["created_date"].notna() &
    (df["closed_date"] < df["created_date"])
)

print("\n--- DATE VALIDATION ---")
print("Missing created dates:", df["created_date"].isna().sum())
print("Closed before created:", negative_date_records.sum())

# 6. Validate unique request IDs
print("\n--- ID VALIDATION ---")
print("Duplicate unique keys:", df["unique_key"].duplicated().sum())

# 7. Validate derived features
print("\n--- FEATURE VALIDATION ---")
print("Resolution days created:", df["resolution_days"].notna().sum())
print("Over 72 hours:", (df["is_over_72_hours"] == 1).sum())
print("Within or equal to 72 hours:", (df["is_over_72_hours"] == 0).sum())
print("Missing 72-hour indicators:", df["is_over_72_hours"].isna().sum())

# 8. Display final dataset information
print("\n--- FINAL DATASET ---")
print("Total records:", len(df))
print("Total columns:", len(df.columns))

# 9. Save feature-engineered dataset
df.to_csv(
    "data/urban_pulse_feature_engineered.csv",
    index=False
)

print("\nFeature-engineered dataset saved successfully.")