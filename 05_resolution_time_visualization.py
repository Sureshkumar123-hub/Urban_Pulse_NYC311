
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Load cleaned dataset
df = pd.read_csv("data/urban_pulse_cleaned.csv")

# 2. Select valid resolution durations
resolution = df["resolution_hours"].dropna()

# 3. Create folder to save graphs
os.makedirs("visuals", exist_ok=True)

# 4. Create histogram
plt.figure(figsize=(10, 5))

plt.hist(resolution, bins=50, edgecolor="black")

plt.axvline(
    resolution.mean(),
    linestyle="--",
    label="Mean"
)

plt.axvline(
    resolution.median(),
    linestyle="--",
    label="Median"
)

plt.title("Distribution of Complaint Resolution Time")
plt.xlabel("Resolution Time (Hours)")
plt.ylabel("Number of Requests")
plt.legend()
plt.tight_layout()

plt.savefig("visuals/resolution_histogram.png")
plt.show()

# 5. Create boxplot
plt.figure(figsize=(10, 4))

plt.boxplot(resolution, orientation="horizontal")

plt.title("Boxplot of Complaint Resolution Time")
plt.xlabel("Resolution Time (Hours)")
plt.tight_layout()

plt.savefig("visuals/resolution_boxplot.png")
plt.show()

print("Both graphs saved successfully in the visuals folder.")
