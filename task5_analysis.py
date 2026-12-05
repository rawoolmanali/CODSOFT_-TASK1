import pandas as pd

# Load extracted book data
df = pd.read_csv("books_data.csv")

# Display first five records
print("First Five Books:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Total books
print("\nTotal Books:", len(df))

# Rating analysis
print("\nBook Ratings:")
print(df["Rating"].value_counts())

# Availability analysis
print("\nBook Availability:")
print(df["Availability"].value_counts())

# Average book price
df["Price"] = (
    df["Price"]
    .str.replace("Â", "", regex=False)
    .str.replace("£", "", regex=False)
    .str.strip()
    .astype(float)
)
print("\nAverage Book Price:", df["Price"].mean())

# Most expensive book
print("\nMost Expensive Book:")
print(df.loc[df["Price"].idxmax()])

# Save analyzed dataset
df.to_csv("analyzed_books.csv", index=False)

print("\nTask 5 Data Analysis Completed Successfully!")