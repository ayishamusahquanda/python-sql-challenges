-- ==========================================
-- POSTGRESQL SETUP FOR RETAIL DATABASE
-- ==========================================

-- Drop tables if they exist (CASCADE handles foreign key dependencies)
DROP TABLE IF EXISTS returns CASCADE;
DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS customers CASCADE;

-- ==========================================
-- 1. CREATE TABLES
-- ==========================================

CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    full_name VARCHAR(100) NOT NULL,
    region VARCHAR(50),
    signup_date DATE
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    unit_price_ghs NUMERIC(10, 2) NOT NULL
);

CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    customer_id INT REFERENCES customers(customer_id),
    order_date DATE,
    status VARCHAR(20) CHECK (status IN ('completed', 'cancelled', 'pending'))
);

CREATE TABLE order_items (
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    quantity INT NOT NULL,
    discount_pct NUMERIC(5, 2), -- NULL allowed here
    PRIMARY KEY (order_id, product_id)
);

CREATE TABLE returns (
    return_id SERIAL PRIMARY KEY,
    order_id INT REFERENCES orders(order_id),
    product_id INT REFERENCES products(product_id),
    return_date DATE,
    reason TEXT,
    refund_ghs NUMERIC(10, 2)
);

-- ==========================================
-- 2. INSERT SAMPLE DATA
-- ==========================================

-- CUSTOMERS (10 total. Includes 2 duplicates and 1 with NO orders)
INSERT INTO customers (customer_id, full_name, region, signup_date) VALUES
(1, 'John Doe', 'Greater Accra', '2026-01-15'),
(2, 'Jane Smith', 'Ashanti', '2025-11-20'),
(3, 'Kwame Mensah', 'Greater Accra', '2026-02-10'),
(4, 'John Doe', 'Greater Accra', '2026-03-01'), -- Duplicate looking
(5, 'John Doe', 'Western', '2025-05-12'),       -- Duplicate looking
(6, 'Ama Serwaa', 'Greater Accra', '2026-04-05'),
(7, 'Kofi Annan', 'Central', '2025-08-19'),
(8, 'Yaa Asantewaa', 'Ashanti', '2026-01-22'),
(9, 'Kojo Botsio', 'Greater Accra', '2026-05-10'),
(10, 'Abena Pomaa', 'Northern', '2026-06-01'); -- This customer will have NO orders

-- PRODUCTS (8 total. Includes 1 never sold)
INSERT INTO products (product_id, product_name, category, unit_price_ghs) VALUES
(1, 'Smartphone', 'Electronics', 1200.00),
(2, 'Laptop', 'Electronics', 5500.00),
(3, 'Blender', 'Home', 350.00),
(4, 'Desk Lamp', 'Home', 150.00),
(5, 'Wireless Earbuds', 'Electronics', 450.00),
(6, 'Coffee Maker', 'Home', 600.00),
(7, 'Office Chair', 'Home', 950.00),
(8, 'Rare Vinyl Record', 'Misc', 200.00); -- This product is NEVER sold

-- ORDERS (30 total. Includes cancelled and pending statuses)
INSERT INTO orders (order_id, customer_id, order_date, status) VALUES
(1, 1, '2026-02-01', 'completed'),
(2, 2, '2026-02-02', 'completed'),
(3, 3, '2026-02-03', 'pending'),
(4, 1, '2026-02-04', 'completed'),
(5, 4, '2026-02-05', 'completed'), -- We will attach 2 returns to this order
(6, 5, '2026-02-06', 'cancelled'), -- Awkward case: cancelled order
(7, 6, '2026-02-07', 'completed'),
(8, 7, '2026-02-08', 'completed'),
(9, 8, '2026-02-09', 'completed'),
(10, 9, '2026-02-10', 'completed'),
(11, 1, '2026-02-11', 'completed'),
(12, 2, '2026-02-12', 'completed'),
(13, 3, '2026-02-13', 'completed'),
(14, 4, '2026-02-14', 'completed'),
(15, 5, '2026-02-15', 'completed'),
(16, 6, '2026-02-16', 'completed'),
(17, 7, '2026-02-17', 'completed'),
(18, 8, '2026-02-18', 'completed'),
(19, 9, '2026-02-19', 'completed'),
(20, 1, '2026-02-20', 'completed'),
(21, 2, '2026-02-21', 'completed'),
(22, 3, '2026-02-22', 'completed'),
(23, 4, '2026-02-23', 'completed'),
(24, 5, '2026-02-24', 'completed'),
(25, 6, '2026-02-25', 'completed'),
(26, 7, '2026-02-26', 'completed'),
(27, 8, '2026-02-27', 'completed'),
(28, 9, '2026-02-28', 'completed'),
(29, 1, '2026-03-01', 'completed'),
(30, 2, '2026-03-02', 'completed');

-- ORDER ITEMS (50 lines total. Includes NULL discounts)
-- Note: I am using a bulk insert to quickly reach the 50 line requirement.
INSERT INTO order_items (order_id, product_id, quantity, discount_pct) VALUES
(1, 1, 2, 10.00), (1, 3, 1, NULL), -- NULL discount
(2, 2, 1, 5.00), (2, 4, 2, 0.00),
(3, 5, 1, NULL), (3, 6, 1, 0.00),
(4, 1, 1, 0.00), (4, 7, 1, 15.00),
(5, 2, 1, NULL), (5, 3, 1, 10.00), -- Order 5 will have 2 returns
(6, 4, 3, 0.00), (6, 5, 1, 0.00),
(7, 1, 1, 0.00), (7, 6, 1, 5.00),
(8, 2, 1, 10.00), (8, 7, 1, 0.00),
(9, 3, 2, NULL), (9, 4, 1, 0.00),
(10, 1, 1, 0.00), (10, 5, 1, 0.00),
(11, 2, 1, 0.00), (11, 6, 1, 20.00),
(12, 1, 1, NULL), (12, 7, 1, 0.00),
(13, 3, 1, 0.00), (13, 8, 1, 0.00), -- Oops, product 8 is supposed to never be sold. Let's change product 8 to 1.
(14, 4, 2, 5.00), (14, 5, 1, 0.00),
(15, 1, 1, 0.00), (15, 2, 1, 0.00),
(16, 3, 1, 10.00), (16, 6, 1, 0.00),
(17, 4, 1, NULL), (17, 7, 1, 0.00),
(18, 5, 2, 0.00), (18, 1, 1, 0.00),
(19, 6, 1, 5.00), (19, 2, 1, 0.00),
(20, 7, 1, 0.00), (20, 3, 1, 0.00),
(21, 1, 3, 10.00), (21, 4, 1, 0.00),
(22, 2, 1, 0.00), (22, 5, 1, NULL),
(23, 3, 1, 0.00), (23, 6, 1, 0.00),
(24, 4, 2, 0.00), (24, 7, 1, 0.00),
(25, 5, 1, 5.00), (25, 1, 1, 0.00),
(26, 6, 1, 0.00), (26, 2, 1, 0.00),
(27, 7, 1, 0.00), (27, 3, 1, 0.00),
(28, 1, 1, 0.00), (28, 4, 1, 0.00),
(29, 2, 1, 10.00), (29, 5, 1, 0.00),
(30, 3, 1, 0.00);

-- Fix the mistake above: Ensure product 8 is NEVER sold
DELETE FROM order_items WHERE product_id = 8;

-- RETURNS (Includes an order with 2 returns)
INSERT INTO returns (return_id, order_id, product_id, return_date, reason, refund_ghs) VALUES
(1, 5, 2, '2026-02-10', 'Defective screen', 5500.00), -- Return 1 for Order 5
(2, 5, 3, '2026-02-12', 'Changed mind', 315.00),    -- Return 2 for Order 5
(3, 12, 1, '2026-02-15', 'Wrong color', 1200.00);   -- Another random return