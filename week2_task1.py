
import pandas as pd

# Load CSV file
df = pd.read_csv("sales_data.csv")

# Display complete data
print("SALES DATA")
print(df)

# Display basic information
print("\nBASIC INFORMATION")
df.info()

# Display statistical summary
print("\nSTATISTICAL SUMMARY")
print(df.describe())

# Display first five rows
print("\nFIRST FIVE ROWS")
print(df.head())
