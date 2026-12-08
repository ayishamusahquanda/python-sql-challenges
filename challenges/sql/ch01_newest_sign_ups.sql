SELECT customer_id,
        full_name,
        region,
        signup_date
FROM customers
WHERE region = 'Greater Accra'
AND signup_date >= '2026-01-01'
AND signup_date <= '2026-12-31'
ORDER BY signup_date DESC;