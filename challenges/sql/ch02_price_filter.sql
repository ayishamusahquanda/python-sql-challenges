SELECT product_id,
        product_name,
        category,
        unit_price_ghs
FROM products
WHERE unit_price_ghs >= 50 AND unit_price_ghs <= 200
AND category IN ('Electronics', 'Home')
ORDER BY unit_price_ghs DESC
LIMIT 5;