--Above-average customers
--Average order value per customer, and then only the customers whose average is above the average of
--all orders.


WITH CustomerOrderValues AS (
    SELECT o.order_id, 
            o.customer_id,
            SUM(oi.quantity * p.unit_price_ghs * (1 - COALESCE(oi.discount_pct, 0) / 100)) AS order_value
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'completed'
GROUP BY o.order_id,
        o.customer_id
),
OverallAverage AS (
SELECT AVG(order_value) AS grand_average
FROM CustomerOrderValues
)

SELECT c.full_name,
        c.region,
        AVG(cov.order_value) AS avg_order_value_per_customer
FROM customers c
JOIN CustomerOrderValues cov ON c.customer_id = cov.customer_id
CROSS JOIN OverallAverage oa
GROUP BY c.customer_id, c.full_name, c.region, oa.grand_average
HAVING AVG(cov.order_value) > oa.grand_average
ORDER BY avg_order_value_per_customer DESC;