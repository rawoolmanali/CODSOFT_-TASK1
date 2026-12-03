 
import pandas as pd
import numpy as np

# Step 1: Load Dataset
df = pd.read_csv("data.csv")

print("Original Dataset:")
print(df)

# Step 2: Check Dataset Information
print("\nDataset Information:")
print(df.info())

# Step 3: Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Step 4: Check Duplicate Records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Step 5: Remove Duplicates
df = df.drop_duplicates()

# Step 6: Handle Missing Values
numeric_columns = df.select_dtypes(include=np.number).columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

categorical_columns = df.select_dtypes(
    include=['object']
).columns

for col in categorical_columns:
    if not df[col].mode().empty:
        df[col] = df[col].fillna(df[col].mode()[0])

# Step 7: Correct Inconsistent Text
for col in categorical_columns:
    df[col] = df[col].str.strip().str.title()

# Step 8: Display Cleaned Dataset
print("\nCleaned Dataset:")
print(df)

# Step 9: Verify Cleaning
print("\nRemaining Missing Values:")
print(df.isnull().sum())

print("\nRemaining Duplicates:")
print(df.duplicated().sum())

# Step 10: Save Cleaned Dataset
df.to_csv("cleaned_dataset.csv", index=False)

print("\nDataset cleaned and saved successfully!")
