import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# Load CSV File
# -------------------------------
# Replace 'sales_data.csv' with your CSV filename
df = pd.read_csv("sales_data.csv")

# Convert Order Date to datetime
df["OrderDate"] = pd.to_datetime(df["OrderDate"])

# -------------------------------
# Monthly Sales Data
# -------------------------------
df["Month"] = df["OrderDate"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

print("Monthly Sales Data:")
print(monthly_sales)

# -------------------------------
# Line Chart - Monthly Sales Trend
# -------------------------------
plt.figure(figsize=(10, 5))
monthly_sales.plot(marker='o', color='blue')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
plt.close()

# -------------------------------
# Bar Chart - Product-wise Sales
# -------------------------------
product_sales = df.groupby("Product")["Sales"].sum().sort_values(ascending=False)

plt.figure(figsize=(10, 6))
product_sales.plot(kind="bar", color="skyblue")
plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("product_sales.png")
plt.close()

# -------------------------------
# Pie Chart - Category Contribution
# -------------------------------
category_sales = df.groupby("Category")["Sales"].sum()

plt.figure(figsize=(7, 7))
plt.pie(
    category_sales,
    labels=category_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Category Contribution")
plt.tight_layout()
plt.savefig("category_contribution.png")
plt.close()

# -------------------------------
# Histogram - Order Values
# -------------------------------
plt.figure(figsize=(8, 5))
plt.hist(df["Sales"], bins=15, color="green", edgecolor="black")
plt.title("Distribution of Order Values")
plt.xlabel("Order Value")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("order_values_histogram.png")
plt.close()

print("\nDashboard charts saved successfully:")
print("- monthly_sales_trend.png")
print("- product_sales.png")
print("- category_contribution.png")
print("- order_values_histogram.png")