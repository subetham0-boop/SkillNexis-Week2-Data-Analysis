
import pandas as pd

# Load CSV file
df = pd.read_csv("sales_data.csv")

print("ORIGINAL DATA")
print(df)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Remove rows with missing values
df_cleaned = df.dropna()

print("\nDATA AFTER HANDLING MISSING VALUES")
print(df_cleaned)

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df_cleaned.duplicated().sum())

# Remove duplicate records
df_cleaned = df_cleaned.drop_duplicates()

print("\nDATA AFTER REMOVING DUPLICATES")
print(df_cleaned)

# Save cleaned data
df_cleaned.to_csv("cleaned_sales_data.csv", index=False)

print("\nCleaned data saved successfully!")
