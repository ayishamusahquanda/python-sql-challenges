SELECT o.order_id,
        c.full_name,
        COUNT(DISTINCT oi.product_id) AS different_products,
        SUM(oi.quantity) AS total_quantity
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
JOIN customers c ON o.customer_id = c.customer_id
GROUP BY o.order_id, c.full_name
HAVING COUNT(DISTINCT oi.product_id) >= 3
    AND SUM(oi.quantity) >= 10
ORDER BY total_quantity DESC;