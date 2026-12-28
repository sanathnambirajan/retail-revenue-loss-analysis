SELECT
    Country,
    ROUND(SUM(CASE WHEN Cancelled = 0 THEN Revenue ELSE 0 END)) AS sales,
    ROUND(-SUM(CASE WHEN Cancelled = 1 THEN Revenue ELSE 0 END)) AS cancelled,
    ROUND(-100.0 * SUM(CASE WHEN Cancelled = 1 THEN Revenue ELSE 0 END)
        / SUM(CASE WHEN Cancelled = 0 THEN Revenue ELSE 0 END), 1) AS cancelled_percent
FROM sales
WHERE ABS(Quantity) < 50000
GROUP BY Country
HAVING sales > 50000
ORDER BY cancelled_percent DESC;
