SELECT
    "group",
    COUNT(*) AS total_users,
    SUM(converted) AS total_conversions,
    ROUND(AVG(converted) * 100, 2) AS conversion_rate
FROM ab_testing
GROUP BY "group";