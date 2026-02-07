import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("sales_data.csv")

# Convert Date column
data["Date"] = pd.to_datetime(data["Date"])

# Feature Engineering
data["Total_Sales"] = data["Quantity"] * data["Price"]
data["Month"] = data["Date"].dt.month

# ---------------- ANALYSIS PART ----------------
monthly_sales = data.groupby("Month")["Total_Sales"].sum()
product_sales = data.groupby("Product")["Total_Sales"].sum()

# ---------------- VISUALIZATION PART (REPLACE THIS PART) ----------------

# Monthly Sales Trend
plt.figure()
monthly_sales.plot(kind="line")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

# Product-wise Sales
plt.figure()
product_sales.plot(kind="bar")
plt.title("Product-wise Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")

# Show all graphs
plt.show()
