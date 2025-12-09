import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("sales_data.csv", parse_dates=["Date"])
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

# Monthly Summary 
df_month = df.resample('M', on='Date').sum(numeric_only=True)

# Line chart - Revenue over time
plt.figure()
plt.plot(df_month.index, df_month["Revenue"], marker='o')
plt.title("Monthly Revenue Trend - 2024")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.grid(True)
plt.savefig("monthly_revenue.png")
plt.close()

# Bar chart - Category Revenue Comparison
cat_revenue = df.groupby("Category")["Revenue"].sum()
plt.figure()
plt.bar(cat_revenue.index, cat_revenue.values)
plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.savefig("category_comparison.png")
plt.close()

# Pie chart - Market Share by Category
plt.figure()
plt.pie(cat_revenue.values, labels=cat_revenue.index, autopct="%1.1f%%")
plt.title("Category Market Share")
plt.savefig("category_share.png")
plt.close()

# Export Summary CSV
summary = df_month[["Revenue"]]
summary.to_csv("monthly_summary.csv")

print("All charts generated and summary exported 🎉")

