SELECT c.customer_id,
        c.full_name
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id
WHERE o.order_id IS NULL;



--SELECT customer_id,
--        full_name
--FROM customers
--WHERE customer_id not in (SELECT customer_id
--FROM orders
--WHERE customer_id IS NOT NULL);

