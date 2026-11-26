CREATE DATABASE IF NOT EXISTS TESTCASES;

CREATE TABLE Products(
product_id INT PRIMARY KEY AUTO_INCREMENT,
product_name VARCHAR(50) NOT NULL,
Category VARCHAR(50),
price DECIMAL(10,2) NOT NULL,
Stock_qty INT,
Discount_Percent INT
);

desc products;

INSERT INTO products(product_name,category,price,stock_qty,discount_percent)
VALUES ('Wireless Mouse', 'Electronics', 650.00, 50, 10),
       ('Mechanical Keyboard', NULL, 999.00, 30, 15),   	  -- Missing category
       ('USB-C Cable', 'Electronics', -125.0, 100, 0),        -- Invalid negative price
       ('Pendrive', 'Accessories', 1500.00, -20, 5),          -- Invalid Stock Qty
	   ('Webcam HD', 'Electronics', 590.99, 40, 120),         -- Impossible discount (>100%)
       ('Desk Lamp', 'Home Office', 340.50, 25, NULL);        -- Missing discount
       
       
-- Always create a backup before modifying data
CREATE TABLE products_backup AS SELECT * FROM products;
select * from products_backup;
 
 
-- Step 1: Extract and Analyze Data for Inconsistencies
 
  -- 1. Check for NULL or empty values
  SELECT * from products 
  WHERE 
	price <0 OR category IS NULL
  OR PRICE < 0 OR Stock_qty is NULL 
  OR Discount_Percent is NULL;
 
 
 -- Output
 -- 9	Mechanical Keyboard		  999.00	30	 15
-- 10	USB-C Cable	Electronics	 -125.00	100	 0
-- 13	Desk Lamp	Home Office   340.50	25	
		

-- 2. Check for out-of-range or negative numbers

SELECT * FROM products
WHERE price <=0 OR
Stock_qty <=0 or
Discount_Percent <0 OR Discount_Percent >100;

-- Output
-- 10	USB-C Cable	Electronics	-125.00	100	0
-- 11	Pendrive	Accessories	1500.00	-20	5
-- 12	Webcam HD	Electronics	590.99	40	120
					

-- Step 2: Cleanse the Data (UPDATE and DELETE)
SET SQL_SAFE_UPDATES = 0;


-- 1. Remove unusable rows (DELETE)
DELETE FROM products
WHERE Category is NULL;


-- 2. Fix  negative prices  (UPDATE)
UPDATE products
SET price=ABS(price)
WHERE price <0;

--  Category null - data inserted
INSERT INTO products(product_name,category,price,stock_qty,discount_percent)
VALUES 
('Mechanical Keyboard', NULL, 999.00, 30, 15), 
('Gaming Keyboard', NULL, 1500.00, 30, 10);
SELECT * FROM products;
--

-- Replace missing categories with 'Uncategorized'
UPDATE products
SET category = 'Uncategorized'
WHERE category IS NULL OR
TRIM('category')='';

SELECT * FROM products;

-- set negative stocks to 0
update products
SET stock_qty =0
WHERE stock_qty<0;


-- Fix missing or impossible discounts (NULL or > 100% set to 0)
UPDATE products
SET discount_Percent = 0
WHERE discount_percent is NULL
OR discount_percent<0
OR discount_percent >100;


SET SQL_SAFE_UPDATES = 1;


-- Step 3: Validate the Cleansed Data

SELECT * from products
WHERE category is NULL OR
price is NULL OR price<=0 OR
Stock_qty is NULL OR Stock_qty <0 OR
discount_percent <0 OR Discount_Percent>100;


SELECT * FROM products;


---------------- ALter --------------------
ALTER TABLE products
MODIFY product_name VARCHAR(100) NOT NULL,
MODIFY category VARCHAR(50) NOT NULL DEFAULT 'Uncategorized',
MODIFY price DECIMAL(10, 2) NOT NULL,
ADD CONSTRAINT chk_price CHECK (price > 0),
ADD CONSTRAINT chk_stock CHECK (stock_quantity >= 0),
ADD CONSTRAINT chk_discount CHECK (discount_percent BETWEEN 0 AND 100);


------------------ -- IF stock is 0 then automatic discount also becomes 0 --------- --
DELIMITER //
CREATE TRIGGER reset_discount_on_zero_stock
BEFORE UPDATE ON products
FOR EACH ROW
BEGIN
    IF NEW.stock_qty <= 0 THEN
        SET NEW.discount_percent = 0;
    END IF;
END//
DELIMITER ;