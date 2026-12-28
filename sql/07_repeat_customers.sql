WITH customers AS (
    SELECT
        CustomerID,
        COUNT(DISTINCT Invoice) AS orders,
        SUM(Revenue) AS revenue
    FROM sales
    WHERE Cancelled = 0
        AND CustomerID IS NOT NULL
        AND Quantity < 50000
    GROUP BY CustomerID
)
SELECT
    CASE WHEN orders = 1 THEN 'One order' ELSE 'Repeat' END AS customer_type,
    COUNT(*) AS customers,
    ROUND(SUM(revenue)) AS revenue,
    ROUND(100.0 * SUM(revenue) / (SELECT SUM(revenue) FROM customers), 1) AS revenue_percent
FROM customers
GROUP BY customer_type;
