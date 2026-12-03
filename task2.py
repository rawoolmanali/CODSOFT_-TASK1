import pandas as pd
import numpy as np

# Step 1: Load Dataset
df = pd.read_csv("data.csv")

print("EXPLORATORY DATA ANALYSIS")

# Step 2: Display Dataset
print("\nFirst Five Rows:")
print(df.head())

# Step 3: Dataset Information
print("\nDataset Information:")
df.info()

# Step 4: Descriptive Statistics
print("\nDescriptive Statistics:")
print(df.describe())

# Step 5: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 6: Analyze Age Distribution
print("\nAge Analysis:")
print(df["Age"].describe())

# Step 7: Analyze Salary
print("\nSalary Analysis:")
print(df["Salary"].describe())

# Step 8: Analyze Customers by City
print("\nCustomers by City:")
print(df["City"].value_counts())

# Step 9: Average Salary by City
print("\nAverage Salary by City:")
print(df.groupby("City")["Salary"].mean())

# Step 10: Correlation Analysis
print("\nCorrelation:")
print(df[["Age", "Salary"]].corr())

# Step 11: Detect Outliers using IQR
for col in ["Age", "Salary"]:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower = Q1 - 1.5 * IQR
    upper = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower) | (df[col] > upper)
    ]

    print(f"\nOutliers in {col}:")
    print(outliers)

print("\nEDA Completed Successfully!")