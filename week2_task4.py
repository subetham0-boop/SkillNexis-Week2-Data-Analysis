
import pandas as pd

# Load sales data
df = pd.read_csv("sales_data.csv")

# Calculate revenue
df["Revenue"] = df["Quantity"] * df["Price"]

# Sort by Category and Revenue
sorted_data = df.sort_values(
    by=["Category", "Revenue"],
    ascending=[True, False]
)

# Display sorted data
print("SORTED SALES DATA")
print(sorted_data)

# Save sorted data
sorted_data.to_csv("sorted_sales_data.csv", index=False)

print("\nSorted data saved successfully!")
