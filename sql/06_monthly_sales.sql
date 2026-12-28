SELECT
    Month,
    ROUND(SUM(CASE WHEN Cancelled = 0 THEN Revenue ELSE 0 END)) AS sales,
    ROUND(-SUM(CASE WHEN Cancelled = 1 THEN Revenue ELSE 0 END)) AS cancelled
FROM sales
WHERE ABS(Quantity) < 50000
GROUP BY Month
ORDER BY Month;
