
import streamlit as st
import pandas as pd
import plotly.express as px
from db_connection import get_connection

# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="URBAN PULSE",
    page_icon="🏙️",
    layout="wide"
)

st.title("URBAN PULSE")
st.subheader("Citizen Complaint Intelligence & Resolution Analytics")

# --------------------------------------------------
# 2. LOAD DATA FROM MYSQL
# --------------------------------------------------

@st.cache_data(ttl=300)
def load_data():
    con = get_connection()

    if con is None:
        return pd.DataFrame()

    try:
        return pd.read_sql(
            "SELECT * FROM service_requests",
            con
        )
    finally:
        con.close()


df = load_data()

if df.empty:
    st.error("Unable to load data from MySQL.")
    st.stop()

# --------------------------------------------------
# 3. DATA PREPARATION
# --------------------------------------------------

df["created_date"] = pd.to_datetime(
    df["created_date"], errors="coerce"
)

df["resolution_hours"] = pd.to_numeric(
    df["resolution_hours"], errors="coerce"
)

df["latitude"] = pd.to_numeric(
    df["latitude"], errors="coerce"
)

df["longitude"] = pd.to_numeric(
    df["longitude"], errors="coerce"
)

# --------------------------------------------------
# 4. DASHBOARD FILTERS
# --------------------------------------------------

st.sidebar.header("Filters")

boroughs = sorted(df["borough"].dropna().unique())

selected_boroughs = st.sidebar.multiselect(
    "Select Borough",
    boroughs,
    default=boroughs
)

complaints = sorted(df["complaint_type"].dropna().unique())

selected_complaints = st.sidebar.multiselect(
    "Select Complaint",
    complaints,
    default=complaints
)

df = df[
    df["borough"].isin(selected_boroughs)
    & df["complaint_type"].isin(selected_complaints)
].copy()

if df.empty:
    st.warning("No records found for the selected filters.")
    st.stop()

# Valid resolution records
valid = df[
    df["resolution_hours"].notna()
    & (df["resolution_hours"] >= 0)
].copy()

# --------------------------------------------------
# 5. KPI SUMMARY
# --------------------------------------------------

total = df["unique_key"].nunique()

closed = int(df["is_closed"].sum())

open_requests = len(df) - closed

median_time = valid["resolution_hours"].median()

over_72 = (
    (valid["resolution_hours"] > 72).mean() * 100
    if len(valid) else 0
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Requests", f"{total:,}")

c2.metric(
    "Closure Rate",
    f"{closed / len(df) * 100:.2f}%"
)

c3.metric("Open Requests", f"{open_requests:,}")

c4.metric(
    "Median Resolution",
    f"{median_time:.2f} hrs" if pd.notna(median_time) else "N/A"
)

c5.metric("Over 72 Hours", f"{over_72:.2f}%")

st.divider()

# --------------------------------------------------
# 6. REUSABLE DISPLAY FUNCTIONS
# --------------------------------------------------

def show_chart(fig, observation):
    st.plotly_chart(fig, use_container_width=True)
    st.info("Key Observation: " + observation)


def show_table(data, observation):
    st.dataframe(data, use_container_width=True)
    st.info("Key Observation: " + observation)


# --------------------------------------------------
# ANALYSIS 1: COMPLAINT CATEGORIES
# --------------------------------------------------

st.header("1. Top 10 Complaint Categories")

category = df["complaint_type"].value_counts().head(10)

fig = px.bar(
    category,
    title="Top 10 Complaint Categories",
    labels={"index": "Complaint", "value": "Requests"}
)

show_chart(
    fig,
    f"{category.index[0]} has the highest number of complaints."
)

# --------------------------------------------------
# ANALYSIS 2: AGENCY WORKLOAD
# --------------------------------------------------

st.header("2. Agency Workload")

agency = df["agency"].value_counts()

fig = px.bar(
    agency,
    title="Agency-wise Complaint Distribution"
)

show_chart(
    fig,
    f"{agency.index[0]} handles the highest number of requests."
)

# --------------------------------------------------
# ANALYSIS 3: BOROUGH DISTRIBUTION
# --------------------------------------------------

st.header("3. Borough-wise Complaints")

borough = df["borough"].value_counts()

fig = px.pie(
    values=borough.values,
    names=borough.index,
    title="Complaint Distribution by Borough"
)

show_chart(
    fig,
    f"{borough.index[0]} has the highest complaint volume."
)

# --------------------------------------------------
# ANALYSIS 4: MONTHLY TREND
# --------------------------------------------------

st.header("4. Monthly Complaint Trend")

df["month"] = df["created_date"].dt.strftime("%Y-%m")

monthly = df.groupby("month").size().reset_index(name="Requests")

fig = px.line(
    monthly,
    x="month",
    y="Requests",
    markers=True,
    title="Monthly Complaint Trend"
)

show_chart(
    fig,
    "The selected dataset covers November 2026 only; "
    "it cannot establish a month-to-month trend."
)

# --------------------------------------------------
# ANALYSIS 5: WEEKDAY DISTRIBUTION
# --------------------------------------------------

st.header("5. Weekday Complaint Distribution")

df["weekday"] = df["created_date"].dt.day_name()

weekday = df["weekday"].value_counts()

fig = px.bar(
    weekday,
    title="Complaints by Weekday"
)

show_chart(
    fig,
    f"{weekday.index[0]} has the highest complaint volume."
)

# --------------------------------------------------
# ANALYSIS 6: HOURLY DISTRIBUTION
# --------------------------------------------------

st.header("6. Hourly Complaint Distribution")

df["hour"] = df["created_date"].dt.hour

hourly = df["hour"].value_counts().sort_index()

fig = px.bar(
    hourly,
    title="Complaints by Hour"
)

show_chart(
    fig,
    f"Hour {hourly.idxmax():02d}:00 has the highest complaint volume."
)

# --------------------------------------------------
# ANALYSIS 7: STATUS DISTRIBUTION
# --------------------------------------------------

st.header("7. Complaint Status")

status = df["status"].value_counts()

fig = px.bar(
    status,
    title="Request Status Distribution"
)

show_chart(
    fig,
    f"{status.index[0]} is the most common recorded status."
)

# --------------------------------------------------
# ANALYSIS 8: RESOLUTION STATISTICS
# --------------------------------------------------

st.header("8. Resolution Time Statistics")

stats = valid["resolution_hours"].describe()

stats_table = pd.DataFrame({
    "Statistic": stats.index,
    "Value": stats.values.round(2)
})

show_table(
    stats_table,
    f"Average resolution is {stats['mean']:.2f} hours "
    f"and median resolution is {stats['50%']:.2f} hours."
)

# --------------------------------------------------
# ANALYSIS 9: MEDIAN BY COMPLAINT
# --------------------------------------------------

st.header("9. Median Resolution by Complaint")

complaint_time = (
    valid.groupby("complaint_type")["resolution_hours"]
    .agg(["count", "median"])
    .reset_index()
)

complaint_time.columns = [
    "Complaint",
    "Valid Requests",
    "Median Hours"
]

complaint_time = complaint_time[
    complaint_time["Valid Requests"] >= 30
].sort_values("Median Hours", ascending=False).head(10)

show_table(
    complaint_time.round(2),
    f"{complaint_time.iloc[0]['Complaint']} has the highest "
    "median resolution time among the displayed categories."
    if not complaint_time.empty else "No category has enough valid records."
)

# --------------------------------------------------
# ANALYSIS 10: MEDIAN BY AGENCY
# --------------------------------------------------

st.header("10. Median Resolution by Agency")

agency_time = (
    valid.groupby("agency")["resolution_hours"]
    .agg(["count", "median"])
    .reset_index()
)

agency_time.columns = [
    "Agency",
    "Valid Requests",
    "Median Hours"
]

agency_time = agency_time[
    agency_time["Valid Requests"] >= 30
].sort_values("Median Hours", ascending=False)

show_table(
    agency_time.round(2),
    "Resolution duration differs by agency. This is not a direct "
    "efficiency ranking because agencies handle different complaint types."
)

# --------------------------------------------------
# ANALYSIS 11: OUTLIERS
# --------------------------------------------------

st.header("11. Resolution Time Outliers")

q1 = valid["resolution_hours"].quantile(0.25)
q3 = valid["resolution_hours"].quantile(0.75)

iqr = q3 - q1
upper = q3 + 1.5 * iqr

outliers = valid[valid["resolution_hours"] > upper]

fig = px.box(
    valid,
    x="resolution_hours",
    title="Resolution Time Box Plot"
)

show_chart(
    fig,
    f"{len(outliers):,} records are above the upper IQR limit. "
    "These should be investigated, not automatically deleted."
)

# --------------------------------------------------
# ANALYSIS 12: SKEWNESS
# --------------------------------------------------

st.header("12. Resolution Time Skewness")

skew = valid["resolution_hours"].skew()

fig = px.histogram(
    valid,
    x="resolution_hours",
    nbins=50,
    title="Resolution Time Distribution"
)

show_chart(
    fig,
    f"Skewness is {skew:.2f}. "
    "A positive value indicates a right-skewed distribution."
)

# --------------------------------------------------
# ANALYSIS 13: GEOGRAPHICAL DISTRIBUTION
# --------------------------------------------------

st.subheader("13. Complaint Location Map")

# Create map dataset
map_data = df[["latitude", "longitude", "borough"]].copy()

# Convert coordinates into numeric values
map_data["latitude"] = pd.to_numeric(
    map_data["latitude"], errors="coerce"
)

map_data["longitude"] = pd.to_numeric(
    map_data["longitude"], errors="coerce"
)

# Remove missing and invalid coordinates
map_data = map_data.dropna(
    subset=["latitude", "longitude"]
)

map_data = map_data[
    map_data["latitude"].between(-90, 90) &
    map_data["longitude"].between(-180, 180)
]

st.write(f"Valid locations: {len(map_data):,}")

if not map_data.empty:

    # Display geographical map
    st.map(
        map_data,
        latitude="latitude",
        longitude="longitude",
        color="#FF4B4B",
        zoom=9,
        use_container_width=True
    )

    st.info(
        "Key Observation: 98,647 requests have usable "
        "latitude and longitude coordinates."
    )

else:
    st.warning("No valid geographical coordinates found.")


# --------------------------------------------------
# ANALYSIS 14: CLOSURE RATE BY AGENCY
# --------------------------------------------------

st.header("14. Agency-wise Closure Rate")

closure = (
    df.groupby("agency")
    .agg(
        Total=("is_closed", "size"),
        Closed=("is_closed", "sum")
    )
    .reset_index()
)

closure["Closure Rate (%)"] = (
    closure["Closed"] / closure["Total"] * 100
)

fig = px.bar(
    closure.sort_values("Closure Rate (%)", ascending=False),
    x="agency",
    y="Closure Rate (%)",
    title="Agency-wise Recorded Closure Rate"
)

show_chart(
    fig,
    "Closure rate is based on the presence of a closed date, "
    "not a direct measure of service quality or efficiency."
)


# --------------------------------------------------
# ANALYSIS 15: HIGH VOLUME AND LONG RESOLUTION
# --------------------------------------------------

st.subheader("15. High Volume and Long Resolution Complaints")

# Keep valid resolution records
valid = df.copy()

valid["resolution_hours"] = pd.to_numeric(
    valid["resolution_hours"], errors="coerce"
)

valid = valid[
    (valid["resolution_hours"] >= 0) &
    (valid["complaint_type"].notna())
]

# Calculate complaint volume and median resolution time
high_volume = (
    valid.groupby("complaint_type")["resolution_hours"]
    .agg(["count", "median"])
    .reset_index()
)

high_volume.columns = [
    "Complaint",
    "Valid Requests",
    "Median Hours"
]

# Select categories with at least 100 valid requests
high_volume = high_volume[
    high_volume["Valid Requests"] >= 100
]

# Select top 10 categories by complaint volume
high_volume = high_volume.nlargest(
    10, "Valid Requests"
)

if not high_volume.empty:

    # Chart 1: Complaint Volume
    fig1 = px.bar(
        high_volume.sort_values("Valid Requests"),
        x="Valid Requests",
        y="Complaint",
        orientation="h",
        text="Valid Requests",
        title="Top 10 High-Volume Complaint Categories",
        labels={
            "Valid Requests": "Number of Complaints",
            "Complaint": "Complaint Category"
        }
    )

    fig1.update_layout(height=500)
    st.plotly_chart(fig1, use_container_width=True)

    # Chart 2: Median Resolution Time
    fig2 = px.bar(
        high_volume.sort_values("Median Hours"),
        x="Median Hours",
        y="Complaint",
        orientation="h",
        text="Median Hours",
        title="Median Resolution Time of High-Volume Complaints",
        labels={
            "Median Hours": "Median Resolution Time (Hours)",
            "Complaint": "Complaint Category"
        }
    )

    fig2.update_layout(height=500)
    st.plotly_chart(fig2, use_container_width=True)

    st.info(
        "Key Observation: These charts compare the 10 most "
        "frequently reported complaint categories by volume "
        "and their median resolution time."
    )

else:
    st.warning("No complaint categories meet the minimum volume requirement.")


# --------------------------------------------------
# FINAL MESSAGE
# --------------------------------------------------

st.divider()


st.caption(
    "Dataset period: 20–30 November 2026. "
)