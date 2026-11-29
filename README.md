# A/B Testing – Website Conversion Rate Optimization

## Project Overview

This project analyzes an A/B testing experiment to compare two website versions:

- **Version A:** Original website (Control Group)
- **Version B:** Modified website (Variant Group)

The main objective is to compare conversion rates, user behavior, and revenue performance to identify which version performs better.

This project uses a simulated dataset of 10,000 users for learning and analytical purposes.

## Tools & Technologies

- **Python:** Data cleaning and statistical analysis
- **Pandas & NumPy:** Data manipulation
- **SciPy:** Two-proportion Z-test
- **SQL (SQLite):** Data querying and analysis
- **Power BI:** Interactive dashboard and visualization
- **Excel/CSV:** Dataset storage

## Project Workflow

1. Generated a simulated dataset containing 10,000 user records.
2. Performed data cleaning and checked for missing values and duplicates.
3. Analyzed user conversions using Python.
4. Conducted a two-proportion Z-test to compare conversion rates.
5. Used SQL to analyze group-wise and revenue performance.
6. Created an interactive Power BI dashboard.
7. Compared A/B groups based on conversions, devices, traffic sources, and revenue.

## 5. Key Analysis Results

| Metric | Group A | Group B |
|---|---:|---:|
| Total Users | 5,013 | 4,987 |
| Total Conversions | 480 | 575 |
| Conversion Rate | 9.58% | 11.53% |
| Total Revenue | 831,258 | 1,017,151 |
| Average Revenue per User | 165.82 | 203.96 |


## 6. Statistical Analysis

A two-proportion Z-test was performed to compare the conversion rates of Group A and Group B.

- Z-statistic: 3.1818
- P-value: 0.001464
- 95% Confidence Interval: 0.75% to 3.16%
- Significance Level: 0.05

### Result

Since the p-value is less than 0.05, the null hypothesis is rejected.

The analysis shows a statistically significant difference between the conversion rates of Group A and Group B.

Group B achieved a higher conversion rate in this simulated experiment.


## 7. Power BI Dashboard

An interactive dashboard was developed using Power BI to visualize the A/B testing results.

### Dashboard Components

- Total Users
- Total Conversions
- Conversion Rate
- Total Revenue
- A/B Group-wise Conversion Comparison
- Device-wise Conversion Analysis
- Traffic Source-wise Conversion Analysis
- A/B Group-wise Conversion Rate Comparison
- A/B Group-wise Revenue Comparison
- Device Filter (Slicer)


## 8. Key Insights

- Group B recorded 575 conversions, compared to 480 in Group A.
- Group B achieved a higher conversion rate of 11.53%.
- Group B generated higher total revenue than Group A.
- Mobile users recorded the highest number of conversions among the three device types.
- The statistical test confirmed a significant difference between the conversion rates.


## 9. Conclusion

This project demonstrates how A/B testing can be used to compare two website versions through data analysis and statistical testing.

Based on the simulated dataset, Group B performed better than Group A in conversion rate and total revenue.

This project provided practical experience in Python, SQL, statistical analysis, and Power BI dashboard development.


## 10. Disclaimer

This project uses simulated data for educational and portfolio purposes. The results do not represent a real-world company experiment.
