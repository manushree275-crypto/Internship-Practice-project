import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("clean_data.csv")

# Convert order date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

print("Dataset loaded successfully!")
print(df.head())

print("\nDataset shape:", df.shape)

#Calculate monthly revenue

df["year_month"] = df["order_date"].dt.to_period("M")

monthly_revenue = df.groupby("year_month")["sales"].sum().sort_index()

print("\nMonthly Revenue:")
print(monthly_revenue)

# Calculate month-on-month growth using NumPy
monthly_values = monthly_revenue.values

mom_growth = np.diff(monthly_values) / monthly_values[:-1] * 100

# Add NaN for the first month
mom_growth = np.insert(mom_growth, 0, np.nan)

print("\nMonth-on-Month Revenue Growth (%):")
print(mom_growth)

# Calculate weekly revenue
df["week"] = df["order_date"].dt.to_period("W")

weekly_revenue = df.groupby("week")["sales"].sum().sort_index()

# Calculate 4-week moving average
moving_average = weekly_revenue.rolling(window=4).mean()

print("\n4-Week Moving Average:")
print(moving_average)

# Find highest and lowest revenue months
highest_month = monthly_revenue.idxmax()
lowest_month = monthly_revenue.idxmin()

print("\nHighest Revenue Month:")
print(highest_month, "=", monthly_revenue.max())

print("\nLowest Revenue Month:")
print(lowest_month, "=", monthly_revenue.min())

# Add month key to the dataset
df["year_month"] = df["order_date"].dt.to_period("M").astype(str)

# Prepare monthly growth data
monthly_summary = pd.DataFrame({
    "year_month": monthly_revenue.index.astype(str),
    "mom_growth_pct": mom_growth
})

# Prepare weekly moving average data
weekly_summary = pd.DataFrame({
    "week_start": weekly_revenue.index.start_time,
    "moving_avg_4_weeks": moving_average.values
})

# Create week key in original dataset
df["week_start"] = df["order_date"].dt.to_period("W").apply(
    lambda period: period.start_time
)

# Merge calculated columns
df = df.merge(monthly_summary, on="year_month", how="left")
df = df.merge(weekly_summary, on="week_start", how="left")

# Remove helper columns
df.drop(columns=["year_month", "week", "week_start"], inplace=True)

# Export final dataset
df.to_csv("numpy_enriched_data.csv", index=False)

print("\nFinal dataset exported successfully!")
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())