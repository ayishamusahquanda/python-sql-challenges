--Biggest spenders
--The top 3 customers overall by total spend, with their name, region and number of orders.


SELECT c.full_name,
        c.region,
        COUNT(DISTINCT o.order_id) AS number_of_orders,
        SUM(oi.quantity * p.unit_price_ghs *(1 - COALESCE(oi.discount_pct, 0) / 100)) AS total_spend
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'completed'
GROUP BY c.customer_id, c.full_name, c.region
ORDER BY total_spend DESC
LIMIT 3;