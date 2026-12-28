SELECT
    CustomerID,
    ROUND(-SUM(Revenue)) AS cancelled
FROM sales
WHERE Cancelled = 1 AND Country = 'Spain'
GROUP BY CustomerID
ORDER BY cancelled DESC
LIMIT 5;
