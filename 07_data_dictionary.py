
import pandas as pd

# 1. Load the feature-engineered dataset
date_columns = [
    "created_date",
    "closed_date",
    "resolution_action_updated_date",
    "due_date",
    "created_date_only"
]

df = pd.read_csv(
    "data/urban_pulse_feature_engineered.csv",
    parse_dates=date_columns
)

print("Total records:", len(df))
print("Total columns:", len(df.columns))

# 2. Describe the derived features
descriptions = {
    "resolution_hours": "Time taken to resolve a complaint in hours.",
    "resolution_days": "Time taken to resolve a complaint in days.",
    "invalid_resolution_duration": "Flag identifying negative resolution durations.",
    "is_closed": "Indicates whether a complaint has a recorded closed date.",
    "is_over_72_hours": "Indicates whether a valid resolution duration exceeds 72 hours.",
    "created_year": "Year in which the complaint was created.",
    "created_month": "Numeric month in which the complaint was created.",
    "created_month_name": "Name of the month in which the complaint was created.",
    "created_weekday": "Weekday on which the complaint was created.",
    "created_hour": "Hour of the day when the complaint was created.",
    "created_date_only": "Complaint creation date without the time component."
}

# 3. Describe transformations for derived features
transformations = {
    "resolution_hours": "Calculated from closed_date minus created_date, converted to hours; invalid negative values set to missing.",
    "resolution_days": "resolution_hours divided by 24.",
    "invalid_resolution_duration": "Set to True when resolution_hours is negative.",
    "is_closed": "1 when closed_date is present; otherwise 0.",
    "is_over_72_hours": "1 when valid resolution_hours > 72; 0 otherwise; missing for invalid or open requests.",
    "created_year": "Extracted from created_date.",
    "created_month": "Extracted from created_date.",
    "created_month_name": "Month name extracted from created_date.",
    "created_weekday": "Weekday name extracted from created_date.",
    "created_hour": "Hour extracted from created_date.",
    "created_date_only": "Time component removed from created_date."
}

# 4. Create data dictionary
dictionary = []

for col in df.columns:

    # Identify original API fields or derived fields
    if col in descriptions:
        source = "Derived from NYC 311 API data"
        meaning = descriptions[col]
        transformation = transformations[col]
    else:
        source = "NYC 311 API"
        meaning = (
            "Original API field: " +
            col.replace("_", " ")
        )
        transformation = "Original source field; cleaned or converted where applicable."

    # Identify analytical use
    if col in ["created_date", "created_date_only",
               "created_year", "created_month",
               "created_month_name", "created_weekday",
               "created_hour"]:
        analytical_use = "Time-based analysis and demand trends"

    elif col in ["resolution_hours", "resolution_days",
                 "is_over_72_hours"]:
        analytical_use = "Complaint resolution performance analysis"

    elif col in ["borough", "incident_zip", "city",
                 "latitude", "longitude"]:
        analytical_use = "Geographical complaint analysis"

    elif col in ["agency", "agency_name"]:
        analytical_use = "Department workload analysis"

    elif col in ["complaint_type", "descriptor"]:
        analytical_use = "Complaint category analysis"

    elif col in ["is_closed", "status"]:
        analytical_use = "Complaint status and closure analysis"

    else:
        analytical_use = "Supporting analysis; confirm suitability based on field meaning"

    dictionary.append({
        "column_name": col,
        "source_name": source,
        "meaning": meaning,
        "data_type": str(df[col].dtype),
        "missing_count": int(df[col].isna().sum()),
        "missing_percentage": round(
            df[col].isna().mean() * 100, 2
        ),
        "transformation": transformation,
        "analytical_use": analytical_use
    })

# 5. Convert dictionary into a DataFrame
data_dictionary = pd.DataFrame(dictionary)

# 6. Save the data dictionary
data_dictionary.to_csv(
    "data/urban_pulse_data_dictionary.csv",
    index=False,
    encoding="utf-8-sig"
)

# 7. Display summary
print("\n--- DATA DICTIONARY SUMMARY ---")
print("Total documented columns:", len(data_dictionary))
print("Total records in source:", len(df))

print("\n--- SAMPLE DATA DICTIONARY ---")
print(data_dictionary.head(15).to_string(index=False))

print("\nData dictionary saved successfully!")