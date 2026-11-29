import sqlite3
import pandas as pd

conn = sqlite3.connect("../dataset/ab_testing.db")

query = """
SELECT
    "group",
    COUNT(*) AS total_users,
    SUM(revenue) AS total_revenue,
    ROUND(AVG(revenue), 2) AS average_revenue
FROM ab_testing
GROUP BY "group";
"""
result = pd.read_sql_query(query, conn)

print(result)

conn.close()