WITH customers AS (
    SELECT
        CustomerID,
        MAX(Country) AS country,
        COUNT(DISTINCT CASE WHEN Cancelled = 0 THEN Invoice END) AS orders,
        ROUND(SUM(Revenue), 2) AS spend,
        DATE(MAX(CASE WHEN Cancelled = 0 THEN InvoiceDate END)) AS last_order
    FROM sales
    WHERE CustomerID IS NOT NULL
        AND ABS(Quantity) < 50000
    GROUP BY CustomerID
    HAVING orders > 0
)
SELECT
    *,
    CAST(JULIANDAY('2011-12-09') - JULIANDAY(last_order) AS INTEGER) AS days_inactive,
    CASE
        WHEN spend < 2000 OR orders < 3 THEN 'Other'
        WHEN JULIANDAY('2011-12-09') - JULIANDAY(last_order) > 180 THEN 'Valuable inactive'
        ELSE 'Valuable active'
    END AS status
FROM customers
ORDER BY spend DESC;
