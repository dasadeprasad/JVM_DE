
EXPLAIN
SELECT *
FROM sales
WHERE product_id = 101;

show indexes from sales;

EXPLAIN
SELECT *
FROM sales
WHERE sale_date = '2025-01-15';

show indexes from sales;


-- 1. Check table
DESC sales;

-- 2. Analyze before indexing
EXPLAIN
SELECT * FROM sales
WHERE product_id = 101;

-- 3. Create indexes
CREATE INDEX idx_product_id
ON sales(product_id);

CREATE INDEX idx_sales_date
ON sales(sale_date);

-- 4. Create composite index
CREATE INDEX idx_product_date
ON sales(product_id, sale_date);

-- 5. Analyze after indexing
EXPLAIN
SELECT * FROM sales
WHERE product_id = 101;

-- 6. Check all indexes
SHOW INDEX FROM sales;

-- 7. Analyze actual execution
EXPLAIN ANALYZE
SELECT * FROM sales
WHERE product_id = 101;


-- Create an index on product_id.
-- Create an index on date.
-- Create a composite index
CREATE INDEX idx_product_date
ON sales(product_id, sale_date);

CREATE INDEX idx_product_id
ON sales(product_id);
