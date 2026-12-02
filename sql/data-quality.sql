
-- Rule 1: Every order must belong to an existing customer.
-- Finds orders whose customer_id does not match any customer.
SELECT o.*
FROM orders o
LEFT JOIN customers c
    ON c.id = o.customer_id
WHERE c.id IS NULL;


-- Rule 2: No two customers should share an email address.
-- Finds all customer records belonging to duplicate email groups.
SELECT *
FROM customers
WHERE email IN (
    SELECT email
    FROM customers
    WHERE email IS NOT NULL
    GROUP BY email
    HAVING COUNT(*) > 1
);


-- Rule 3: Every order item must have a quantity of at least 1.
-- Finds missing, zero, or negative quantities.
SELECT *
FROM order_items
WHERE quantity IS NULL OR quantity < 1;


-- Rule 4: No product should have negative stock.
-- Finds products with stock below zero.
SELECT *
FROM products
WHERE stock < 0;


-- Rule 5: Every order must have at least one order item.
-- Finds orders that have no matching order_items records.
SELECT o.*
FROM orders o
LEFT JOIN order_items oi
    ON oi.order_id = o.id
WHERE oi.id IS NULL;
