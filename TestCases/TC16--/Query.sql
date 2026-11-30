CREATE VIEW data_quality_issues AS

-- 1. Missing Data (Completeness)
SELECT 'Missing Email or Amount' AS issue, order_id
FROM orders
WHERE customer_email IS NULL OR order_amount IS NULL

UNION ALL

-- 2. Duplicates (Uniqueness)
SELECT 'Duplicate Order ID' AS issue, order_id
FROM orders
GROUP BY order_id
HAVING COUNT(*) > 1

UNION ALL

-- 3. Bad Logic (Consistency)
SELECT 'Negative Amount or Bad Date' AS issue, order_id
FROM orders
WHERE order_amount < 0 OR ship_date < order_date;