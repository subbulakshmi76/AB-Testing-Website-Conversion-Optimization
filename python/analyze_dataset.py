
import pandas as pd

# Load dataset
df = pd.read_csv("../dataset/ab_testing_data.csv")

# Basic information
print("TOTAL RECORDS:", len(df))

print("\nDATASET INFORMATION:")
print(df.info())

# Missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())

# Duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Group count
print("\nGROUP DISTRIBUTION:")
print(df["group"].value_counts())

# Conversion rate
print("\nCONVERSION ANALYSIS:")
conversion = df.groupby("group")["converted"].agg(
    ["count", "sum", "mean"]
)

conversion["conversion_rate"] = conversion["mean"] * 100

print(conversion)

# Revenue analysis
print("\nREVENUE ANALYSIS:")
print(df.groupby("group")["revenue"].agg(
    ["sum", "mean"]
))
