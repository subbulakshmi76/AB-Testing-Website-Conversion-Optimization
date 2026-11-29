
import pandas as pd
import numpy as np
from scipy.stats import norm

# Load dataset
df = pd.read_csv("../dataset/ab_testing_data.csv")

# Group A and B data
A = df[df["group"] == "A"]
B = df[df["group"] == "B"]

# Sample sizes
nA = len(A)
nB = len(B)

# Number of conversions
convA = A["converted"].sum()
convB = B["converted"].sum()

# Conversion rates
pA = convA / nA
pB = convB / nB

# Hypothesis testing
H0 = "No significant difference"
H1 = "Significant difference exists"

# Pooled proportion
pooled = (convA + convB) / (nA + nB)

# Standard error
SE = np.sqrt(pooled * (1 - pooled) * (1/nA + 1/nB))

# Z-score
z_score = (pB - pA) / SE

# Two-tailed p-value
p_value = 2 * (1 - norm.cdf(abs(z_score)))

# 95% Confidence Interval
SE_ci = np.sqrt(
    (pA * (1-pA) / nA) +
    (pB * (1-pB) / nB)
)

lower = (pB - pA) - 1.96 * SE_ci
upper = (pB - pA) + 1.96 * SE_ci

# Results
print("A/B TESTING RESULTS")
print("-------------------")
print("Group A Conversion Rate:", round(pA * 100, 2), "%")
print("Group B Conversion Rate:", round(pB * 100, 2), "%")
print("Z-score:", round(z_score, 4))
print("P-value:", round(p_value, 6))

print("\n95% CONFIDENCE INTERVAL")
print(round(lower * 100, 2), "% to", round(upper * 100, 2), "%")

# Final decision
if p_value < 0.05:
    print("\nResult: Reject Null Hypothesis")
    print("The conversion rate difference is statistically significant.")
else:
    print("\nResult: Fail to Reject Null Hypothesis")
    print("The conversion rate difference is not statistically significant.")
