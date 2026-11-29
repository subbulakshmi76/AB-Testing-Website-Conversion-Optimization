
import pandas as pd
import numpy as np

np.random.seed(42)

n = 10000

data = {
    "user_id": [f"U{i:05d}" for i in range(1, n + 1)],
    "group": np.random.choice(["A", "B"], n),
    "device": np.random.choice(["Mobile", "Desktop", "Tablet"], n),
    "traffic_source": np.random.choice(
        ["Organic", "Paid", "Social", "Email"], n
    ),
    "clicks": np.random.randint(1, 10, n),
    "experiment_date": pd.date_range(
        start="2026-01-01", periods=n, freq="h"
    ).date
}

df = pd.DataFrame(data)

# Conversion probability for each group
probability = np.where(df["group"] == "A", 0.10, 0.12)

df["converted"] = np.random.binomial(1, probability)

# Revenue only for converted users
df["revenue"] = np.where(
    df["converted"] == 1,
    np.random.randint(500, 3001, n),
    0
)

# Save dataset
df.to_csv("../dataset/ab_testing_data.csv", index=False)

print("Dataset generated successfully!")
print(df.head())
print("Total records:", len(df))
