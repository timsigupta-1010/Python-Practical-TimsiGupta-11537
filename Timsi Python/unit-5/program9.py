
# Unit 5 - Question 5.1
# Sales Data Cleaning and Aggregation

import pandas as pd
import numpy as np

# Create dataset
data = {
    "Order_ID": range(1, 16),
    "Date": ["2026-12-01"] * 15,
    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],
    "Category": [
        "Food", "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Food", "Clothing", "Electronics",
        "Food", "Clothing", "Electronics", "Food", "Clothing"
    ],
    "Product": [
        "Rice", "Shirt", "Milk", "Phone", "Jeans",
        "Bread", "Laptop", "Oil", "Shoes", "Watch",
        "Sugar", "Jacket", "Tablet", "Tea", "Dress"
    ],
    "Units_Sold": [
        10, 5, np.nan, 3, 8,
        6, 2, 9, 4, 7,
        5, np.nan, 3, 8, 6
    ],
    "Unit_Price": [
        50, 500, 40, 20000, 1000,
        30, 50000, 150, 800, 2000,
        45, 1500, np.nan, 100, 1200
    ]
}

df = pd.DataFrame(data)

# Add 2 duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- ORIGINAL DATA ---")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales using Series
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- CLEANED DATA ---")
print(df)

# loc and iloc
print("\nUsing loc:")
print(df.loc[0:4, ["Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:5, 0:4])

# Group by Region
print("\nRegion Summary:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory Summary:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical description
print("\nStatistical Description:")
print(df.describe())

# Save cleaned data
df.to_csv("cleaned_sales.csv", index=False)

print("\nFile saved as cleaned_sales.csv")
