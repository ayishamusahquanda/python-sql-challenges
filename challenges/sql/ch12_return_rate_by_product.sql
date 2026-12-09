-- Return rate by product
-- For each product: units sold, units returned and the return rate as a percentage. Check your units-sold
-- total against S4. If it no longer matches after you add returns, find out why before you move on.


WITH UnitsSold AS (
    SELECT oi.product_id,
            SUM(oi.quantity) AS total_sold
    FROM order_items oi
    JOIN orders o ON oi.order_id = o.order_id
    WHERE o.status != 'cancelled'
    GROUP BY oi.product_id
),
UnitsReturned AS (
    SELECT product_id,
            COUNT(return_id) AS total_returned
    FROM returns
    GROUP BY product_id
)

SELECT p.product_name,
        COALESCE(us.total_sold, 0) AS units_sold,
        COALESCE(ur.total_returned, 0) AS units_returned,
        ROUND(
            (COALESCE(ur.total_returned, 0)::NUMERIC / NULLIF(us.total_sold, 0)) * 100, 2
        ) AS return_rate_pct
FROM products p
LEFT JOIN UnitsSold us ON p.product_id = us.product_id
LEFT JOIN UnitsReturned ur ON p.product_id = ur.product_id
ORDER BY return_rate_pct DESC;