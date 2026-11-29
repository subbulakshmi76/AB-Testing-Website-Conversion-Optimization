
import pandas as pd
import sqlite3

# Read CSV dataset
df = pd.read_csv("../dataset/ab_testing_data.csv")

# Create SQLite database
conn = sqlite3.connect("../dataset/ab_testing.db")

# Import CSV into SQL table
df.to_sql("ab_testing", conn, if_exists="replace", index=False)

print("Data imported successfully!")

# Check total records
result = pd.read_sql(
    "SELECT COUNT(*) AS total_users FROM ab_testing",
    conn
)

print(result)

conn.close()
