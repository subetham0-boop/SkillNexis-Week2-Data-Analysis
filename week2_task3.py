
import pandas as pd

# Load sales data
df = pd.read_csv("sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Group by category
category_revenue = df.groupby("Category")["Revenue"].sum()

# Display result
print("TOTAL REVENUE BY CATEGORY")
print(category_revenue)

# Save result
category_revenue.to_csv("category_revenue.csv")

print("\nResult saved successfully!")
