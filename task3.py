import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("data.csv")

# Set visualization style
sns.set_style("whitegrid")


# 1. BAR CHART
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="City")

plt.title("Customer Distribution by City")
plt.xlabel("City")
plt.ylabel("Number of Customers")

plt.savefig("bar_chart.png")
plt.show()


# 2. LINE CHART
plt.figure(figsize=(8, 5))

sns.lineplot(
    data=df.sort_values("Age"),
    x="Age",
    y="Salary",
    marker="o"
)

plt.title("Age vs Salary")
plt.xlabel("Age")
plt.ylabel("Salary")

plt.savefig("line_chart.png")
plt.show()


# 3. PIE CHART
city_counts = df["City"].value_counts()

plt.figure(figsize=(7, 7))

plt.pie(
    city_counts,
    labels=city_counts.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Customer Distribution by City")

plt.savefig("pie_chart.png")
plt.show()


# 4. HISTOGRAM
plt.figure(figsize=(8, 5))

sns.histplot(
    df["Salary"].dropna(),
    bins=5,
    kde=True
)

plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")

plt.savefig("histogram.png")
plt.show()


# 5. SCATTER PLOT
plt.figure(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x="Age",
    y="Salary",
    hue="City",
    s=100
)

plt.title("Age vs Salary by City")
plt.xlabel("Age")
plt.ylabel("Salary")

plt.savefig("scatter_plot.png")
plt.show()


print("All visualizations created successfully!")