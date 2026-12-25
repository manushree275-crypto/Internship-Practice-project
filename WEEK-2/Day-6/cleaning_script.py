import pandas as pd

# Load the Superstore dataset
df = pd.read_csv("Sample - Superstore.csv", encoding="latin1")

# Display basic information
print("First 5 rows:")
print(df.head())

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:")
print(df.duplicated().sum())

#cleaning function
def clean_data(data):

    # Make a copy of original data
    data = data.copy()

    # Normalize column names
    data.columns = (
        data.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_").str.replace("-", "_")
    )

    # Remove duplicate rows
    data = data.drop_duplicates()

    # Fill numeric missing values with median
    numeric_cols = data.select_dtypes(include="number").columns

    for col in numeric_cols:
        data[col] = data[col].fillna(data[col].median())

    # Convert date columns
    date_cols = ["order_date", "ship_date"]

    for col in date_cols:
        data[col] = pd.to_datetime(data[col], errors="coerce")

    return data


# Apply cleaning function
cleaned_df = clean_data(df)

print("\nCleaned dataset information:")
print(cleaned_df.info())

print("\nCleaned column names:")
print(cleaned_df.columns.tolist())

# Export cleaned dataset
import os

output_path = os.path.join(os.getcwd(), "clean_data.csv")
cleaned_df.to_csv(output_path, index=False)

print("File saved at:", output_path)
print("Final shape:", cleaned_df.shape)
print("Remaining missing values:", cleaned_df.isnull().sum().sum())
print("Remaining duplicates:", cleaned_df.duplicated().sum())

# Data Quality Checks

print("\n--- DATA QUALITY REPORT ---")

print("1. Missing values:", cleaned_df.isnull().sum().sum())
print("2. Duplicate rows:", cleaned_df.duplicated().sum())
print("3. Negative sales:", (cleaned_df["sales"] < 0).sum())
print("4. Invalid quantities:", (cleaned_df["quantity"] <= 0).sum())
print("5. Invalid discounts:", (
    (cleaned_df["discount"] < 0) |
    (cleaned_df["discount"] > 1)
).sum())

print("\nData quality checks completed!")