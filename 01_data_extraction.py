
import requests
import pandas as pd
import time

# API URL
url = "https://data.cityofnewyork.us/resource/erm2-nwe9.json"

# Extraction settings
total_records = 100000
batch_size = 1000

# Store all extracted records
all_records = []

# Extract data in batches
for offset in range(0, total_records, batch_size):

    params = {
        "$limit": batch_size,
        "$offset": offset,
        "$order": "created_date DESC, unique_key DESC",
        "$where": "created_date >= '2020-01-01T00:00:00.000'"
    }

    response = requests.get(url, params=params, timeout=60)

    response.raise_for_status()

    batch = response.json()

    if len(batch) == 0:
        print("No more records available")
        break

    all_records.extend(batch)

    print("Extracted records:", len(all_records))

    time.sleep(0.2)

# Convert records into DataFrame
df = pd.DataFrame(all_records)

# Save as CSV
df.to_csv("data/urban_pulse_raw.csv", index=False)

print("Data extraction completed")
print("Total records:", len(df))
print("Total columns:", len(df.columns))