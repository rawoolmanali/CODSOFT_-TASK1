
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load customer dataset
df = pd.read_csv("customer_data.csv")

# Display dataset
print("First 5 Customer Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Basic statistics
print("\nCustomer Statistics:")
print(df.describe())

# Total customers
print("\nTotal Customers:", df["CustomerID"].nunique())

# Average purchase amount
print("\nAverage Purchase Amount:", df["PurchaseAmount"].mean())

# Customer analysis by city
print("\nCustomers by City:")
print(df["City"].value_counts())

# Average purchase by city
print("\nAverage Purchase Amount by City:")
print(df.groupby("City")["PurchaseAmount"].mean())

# Purchase analysis by product category
print("\nPurchase by Product Category:")
print(df.groupby("ProductCategory")["PurchaseAmount"].sum())

# Customer segmentation by age
df["AgeGroup"] = pd.cut(
    df["Age"],
    bins=[0, 25, 35, 50, 100],
    labels=["18-25", "26-35", "36-50", "Above 50"]
)

print("\nCustomer Segmentation by Age:")
print(df["AgeGroup"].value_counts())

# Save analyzed dataset
df.to_csv("customer_analysis.csv", index=False)

# Visualization 1: Customers by City
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="City")
plt.title("Number of Customers by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")
plt.savefig("customers_by_city.png")
plt.show()

# Visualization 2: Purchase Amount by Category
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="ProductCategory", y="PurchaseAmount")
plt.title("Average Purchase Amount by Category")
plt.xlabel("Product Category")
plt.ylabel("Average Purchase Amount")
plt.savefig("purchase_by_category.png")
plt.show()

# Visualization 3: Customer Age Distribution
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x="Age", bins=5)
plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")
plt.savefig("customer_age_distribution.png")
plt.show()

# Visualization 4: Purchase Amount by City
plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="City", y="PurchaseAmount")
plt.title("Average Purchase Amount by City")
plt.xlabel("City")
plt.ylabel("Average Purchase Amount")
plt.savefig("purchase_by_city.png")
plt.show()

print("\nTask 4 Customer Data Analysis Completed Successfully!")