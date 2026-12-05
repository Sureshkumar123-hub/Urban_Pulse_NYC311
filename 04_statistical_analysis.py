
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/urban_pulse_cleaned.csv")

# Select valid resolution durations
resolution = df["resolution_hours"].dropna()

# Descriptive statistics
print("\n--- RESOLUTION TIME DESCRIPTIVE STATISTICS ---")

print("Count:", resolution.count())
print("Mean:", resolution.mean())
print("Median:", resolution.median())
print("Mode:", resolution.mode().iloc[0])
print("Minimum:", resolution.min())
print("Maximum:", resolution.max())
print("Range:", resolution.max() - resolution.min())

# Quartiles and IQR
Q1 = resolution.quantile(0.25)
Q2 = resolution.quantile(0.50)
Q3 = resolution.quantile(0.75)

IQR = Q3 - Q1

print("\n--- QUARTILES AND IQR ---")
print("Q1:", Q1)
print("Q2:", Q2)
print("Q3:", Q3)
print("IQR:", IQR)

# Variance and standard deviation
print("\n--- SPREAD ---")
print("Variance:", resolution.var())
print("Standard Deviation:", resolution.std())

# Skewness
print("\n--- SKEWNESS ---")
print("Skewness:", resolution.skew())

# IQR outlier limits
lower_limit = Q1 - (1.5 * IQR)
upper_limit = Q3 + (1.5 * IQR)

outliers = resolution[
    (resolution < lower_limit) |
    (resolution > upper_limit)
]

print("\n--- OUTLIER ANALYSIS ---")
print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)
print("Outlier Count:", len(outliers))
print("Outlier Percentage:", (len(outliers) / len(resolution)) * 100)