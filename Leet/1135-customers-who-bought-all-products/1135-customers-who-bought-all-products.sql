-- SELECT c.customer_id
-- FROM customer c
-- JOIN product p
-- ON c.product_key = p.product_key
-- GROUP BY customer_id
-- HAVING COUNT(DISTINCT c.product_key) = (SELECT COUNT(*) FROM product)

# but if c.product_key is guaranteed to be valid:
SELECT customer_id
FROM customer
GROUP BY customer_id
HAVING COUNT(DISTINCT product_key) = (SELECT COUNT(*) FROM product)