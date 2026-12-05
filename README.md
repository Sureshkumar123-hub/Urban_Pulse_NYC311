**URBAN PULSE
Citizen Complaint Intelligence
& Resolution Analytics**


 
**1. Executive Summary**
Urban Pulse is a data analytics project that examines New York City 311 service requests. The project uses complaint records to understand which issues are reported most frequently, where requests are concentrated, how request volumes vary by time, and how long closed requests take to reach resolution. The analysis is presented through a Streamlit dashboard connected to a MySQL database.
The working dataset contains 100,000 service-request records from the selected snapshot, with creation dates ranging from 20 November 2026 to 30 November 2026. It is a short-period snapshot, not a multi-year time series; therefore, the project does not claim long-term monthly or yearly trends.

**2. Problem Statement**
Citizens submit service requests for a wide range of civic issues. Without structured analysis, it can be difficult to identify the most common complaint categories, compare request patterns across boroughs and agencies, understand resolution-time behaviour, and locate areas with high complaint activity.
Urban Pulse organizes and analyses the available 311 records to provide a clearer, evidence-based view of complaint volume, geographic distribution, and resolution performance.

**3. Project Objectives**
•	Collect and validate a fixed dataset of 100,000 NYC 311 service-request records.
•	Clean the data and review missing values, duplicates, invalid dates, and resolution durations.
•	Create useful analytical features such as year, month, weekday, hour, resolution hours, and closure indicators.
•	Use descriptive statistics and visualizations to understand complaint patterns and resolution-time distribution.
•	Store the analysis-ready records in MySQL for structured querying.
•	Build a Streamlit dashboard that presents key performance indicators, filters, charts, tables, and observations.
•	Explore classification modelling using tree-based methods and evaluate it with accuracy, precision, and recall, where appropriate.

**4. Dataset Overview**
Item	Project detail
Data source	NYC 311 Service Requests Open Data API
API endpoint	https://data.cityofnewyork.us/resource/erm2-nwe9.json
Dataset size	100,000 records
Time coverage	20 November 2026 to 30 November 2026
Raw columns	44
Feature-engineered columns	55
Database	urban_pulse_db
Main table	service_requests
Primary identifier	unique_key

Important scope note: The project uses the selected 100,000-record snapshot. The date range is limited to the dates shown above. Results should be interpreted as findings from this dataset and not as a representation of all NYC complaints over multiple years.

**5. Tools and Technologies**
Tool / technology	Purpose
Python	Data extraction, validation, cleaning, feature engineering, and analysis
Pandas / NumPy	Data manipulation and numerical calculations
Matplotlib / Plotly	Statistical and interactive visualizations
MySQL	Structured storage and SQL-based analysis
MySQL Workbench	Database creation, query execution, and inspection
Streamlit	Interactive dashboard and presentation layer
Visual Studio Code	Development environment

**6. Project Workflow**
1.	Data extraction: Retrieve the selected 100,000 records from the NYC 311 API and save the raw CSV.
2.	Data validation: Check row count, column count, data types, duplicate identifiers, missing values, and date range.
3.	Data cleaning: Handle data-quality issues while preserving meaningful missing values, especially for open requests.
4.	Statistical analysis: Calculate descriptive statistics and examine resolution-time distribution, skewness, and outliers.
5.	Feature engineering: Create analytical columns such as resolution_hours, resolution_days, is_closed, and date/time features.
6.	MySQL loading: Load the analysis-ready dataset into urban_pulse_db.service_requests.
7.	SQL analysis: Use SQL queries to summarize complaint categories, agencies, boroughs, status, resolution time, and closure rates.
8.	Streamlit dashboard: Display KPIs, filters, charts, location map, and key observations in one dashboard.
   
**7. Data Quality and Preparation**
Validation / preparation item	Recorded result
Raw records	100,000
Raw columns	44
Duplicate unique keys	0
Missing created_date	0
Missing closed_date	28,020
Negative resolution durations	75
Closed requests based on is_closed	71,980
Open requests based on is_closed	28,020
Valid resolution durations	71,905
Feature-engineered columns	55
Missing closed dates are expected for requests that were still open at the time represented in the dataset. They should not automatically be replaced with an average or zero. The 75 negative resolution durations were treated as invalid for resolution-time statistical analysis.

**8. Feature Engineering**
•	resolution_hours: elapsed time between request creation and closure, expressed in hours.
•	resolution_days: resolution_hours converted into days.
•	is_closed: indicator used to distinguish closed and open requests.
•	is_over_72_hours: indicator for valid requests taking more than 72 hours to resolve.
•	created_date_only: date component extracted from the creation timestamp.
•	created_year, created_month, created_month_name: calendar features.
•	created_weekday and created_hour: time-based features for pattern analysis.

**9. Key Statistical Findings**
Measure	Value
Valid resolution records	71,905
Mean resolution time	15.58 hours
Median resolution time	2.41 hours
Mode	0 hours
Minimum	0 hours
Maximum	221.34 hours
First quartile (Q1)	0.71 hours
Third quartile (Q3)	16.78 hours
Interquartile range (IQR)	16.07 hours
Standard deviation	27.73 hours
Variance	768.71 hours²
Skewness	+2.60

Interpretation: The mean is considerably higher than the median and the skewness is positive. This indicates a right-skewed distribution: many valid requests have relatively short resolution times, while a smaller group takes much longer and pulls the mean upward. The median is therefore a useful measure of a typical resolution duration.
Using the IQR rule, the upper outlier threshold is approximately 40.89 hours. Approximately 10,819–10,820 valid records fall above the threshold, depending on the quartile calculation method. These observations should be investigated rather than automatically deleted.

**10. Key Analysis and Findings**
Analysis	Finding / interpretation
1. Top complaint categories	Illegal Parking (17,290), HEAT/HOT WATER (14,325), and Noise - Residential (11,439) were the three largest categories in the recorded analysis.
2. Agency-wise requests	NYPD recorded 44,691 requests, followed by HPD with 28,649.
3. Borough-wise requests	Brooklyn recorded 31,216 requests, followed by Queens (23,905), Manhattan (20,759), and the Bronx (20,699).
4. Monthly distribution	The selected dataset covers November 2026 only. It cannot support a meaningful month-to-month trend comparison.
5. Weekday distribution	Sunday recorded 19,755 requests and Saturday 19,444 in the analyzed snapshot.
6. Hourly distribution	The highest hourly count was at 13:00, with 6,063 requests.
7. Request status	The status field includes Closed, Open, In Progress, Assigned, and Pending. Status labels should not be confused with the separate is_closed indicator.
8. Resolution-time statistics	Mean resolution was 15.58 hours and median resolution was 2.41 hours.
9. Complaint-wise resolution	Among categories meeting the minimum valid-record threshold, Rodent had a median of 72.23 hours and WATER LEAK had a median of 68.03 hours.
10. Agency-wise resolution	Median resolution times vary by agency. Comparisons should account for differences in complaint type, complexity, and workload.
11. Outlier analysis	About 15.05% of valid resolution durations were above the IQR upper threshold.
12. Resolution-time skewness	Skewness of approximately +2.60 confirms a positively skewed distribution.
13. Complaint location map	98,647 records had usable latitude and longitude pairs (98.647% of the dataset).
14. Closure rate by agency	Closure rates differ substantially by agency. They are descriptive snapshot measures, not a direct ranking of agency efficiency.
15. High-volume and long-resolution complaints	The analysis compares the ten highest-volume categories with their median resolution times. HEAT/HOT WATER is notable for its comparatively high median resolution time among high-volume categories.

**11. Dashboard Design**
The Streamlit dashboard brings the main findings together on one page. It includes summary KPI cards, filters for borough and complaint type, analytical charts, a geographical complaint map, and short key observations.
•	KPI cards summarize the selected records, open/closed requests, and resolution measures available in the dashboard.
•	Filters allow users to focus on selected boroughs or complaint categories.
•	Horizontal bar charts are used where category names are long, improving readability.
•	The complaint location map uses latitude and longitude to show the geographical distribution of requests.
•	Analysis 15 uses separate bar charts to compare complaint volume and median resolution hours.

**12. Limitations**
•	The dataset is a 100,000-record snapshot covering 20–30 November 2026, not a multi-year dataset.
•	Open requests do not have a completed resolution duration and are excluded from valid resolution-time statistics.
•	A short observation window limits conclusions about seasonality and long-term trends.
•	Agency closure rates and median resolution times are descriptive and do not by themselves measure service quality or efficiency.
•	The geographical map shows records with usable coordinates; missing-coordinate records cannot be plotted.

**13. Conclusion**
Urban Pulse demonstrates an end-to-end data analytics workflow, from data extraction and validation through cleaning, statistical analysis, SQL querying, visualization, and dashboard development. The analysis identifies the most frequently reported complaint categories, differences across agencies and boroughs, the geographical spread of requests, and the strongly right-skewed nature of resolution durations.
The results can help analysts and decision-makers identify areas that may deserve closer investigation. The findings should be interpreted within the limits of the selected dataset and observation period.

