
import pandas as pd

# Load sales data
df = pd.read_csv("sales_data.csv")

# Select numerical columns
numerical_data = df.select_dtypes(include="number")

# Create correlation matrix
correlation_matrix = numerical_data.corr()

# Display correlation matrix
print("CORRELATION MATRIX")
print(correlation_matrix)

# Save correlation matrix
correlation_matrix.to_csv("correlation_matrix.csv")

print("\nCorrelation matrix saved successfully!")
