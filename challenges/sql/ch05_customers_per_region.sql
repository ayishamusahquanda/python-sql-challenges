SELECT region, COUNT(customer_id) AS customer_count
FROM customers
GROUP BY region
ORDER BY customer_count DESC;