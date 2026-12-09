SELECT SUM(oi.quantity * p.unit_price_ghs * (1 - COALESCE(oi.discount_pct, 0) / 100)) AS total_revenue
FROM order_items oi
JOIN orders o ON oi.order_id = o.order_id
JOIN products p ON oi.product_id = p.product_id
WHERE o.status = 'completed';