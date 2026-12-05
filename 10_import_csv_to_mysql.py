
import pandas as pd
import mysql.connector

# 1. Load the CSV file
df = pd.read_csv(
    "data/urban_pulse_feature_engineered.csv",
    low_memory=False
)

print("CSV records:", len(df))
print("CSV columns:", len(df.columns))

# 2. Convert date columns
datetime_columns = [
    "created_date",
    "closed_date",
    "resolution_action_updated_date",
    "due_date"
]

for col in datetime_columns:
    df[col] = pd.to_datetime(df[col], errors="coerce")

# Convert date-only column
df["created_date_only"] = pd.to_datetime(
    df["created_date_only"], errors="coerce"
).dt.date

# 3. Convert identifier columns to text
for col in ["incident_zip", "bbl"]:
    df[col] = df[col].apply(
        lambda x: str(int(x)) if pd.notna(x) else None
    )

# 4. Convert missing values to Python None
df = df.astype(object).where(pd.notna(df), None)

# 5. Convert pandas timestamps to Python datetime
for col in datetime_columns:
    df[col] = df[col].apply(
        lambda x: x.to_pydatetime() if x is not None else None
    )

# 6. Prepare column names in the same order as MySQL
columns = [
    "unique_key", "created_date", "closed_date", "agency",
    "agency_name", "complaint_type", "descriptor", "incident_zip",
    "incident_address", "street_name", "cross_street_1",
    "cross_street_2", "address_type", "city", "facility_type",
    "status", "resolution_description",
    "resolution_action_updated_date", "community_board",
    "police_precinct", "borough", "open_data_channel_type",
    "park_facility_name", "park_borough", "intersection_street_1",
    "intersection_street_2", "council_district",
    "x_coordinate_state_plane", "y_coordinate_state_plane",
    "latitude", "longitude", "location", "location_type",
    "landmark", "bbl", "descriptor_2", "vehicle_type",
    "taxi_pick_up_location", "bridge_highway_name",
    "bridge_highway_segment", "bridge_highway_direction",
    "taxi_company_borough", "road_ramp", "due_date",
    "resolution_hours", "invalid_resolution_duration",
    "is_closed", "created_year", "created_month",
    "created_month_name", "created_weekday", "created_hour",
    "resolution_days", "is_over_72_hours", "created_date_only"
]

# 7. Prepare the INSERT statement
column_names = ", ".join(columns)
placeholders = ", ".join(["%s"] * len(columns))

insert_query = f"""
INSERT INTO service_requests ({column_names})
VALUES ({placeholders})
"""

# 8. Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="12345",
    database="urban_pulse_db"
)

cursor = connection.cursor()

# 9. Insert records in batches
batch_size = 1000
total_records = len(df)

try:
    for start in range(0, total_records, batch_size):

        batch = df.iloc[start:start + batch_size]

        records = list(
            batch[columns].itertuples(index=False, name=None)
        )

        cursor.executemany(insert_query, records)
        connection.commit()

        print(
            f"Imported {min(start + batch_size, total_records)} "
            f"/ {total_records} records"
        )

    print("\nCSV import completed successfully!")

except mysql.connector.Error as error:
    connection.rollback()
    print("Import error:", error)

finally:
    cursor.close()
    connection.close()