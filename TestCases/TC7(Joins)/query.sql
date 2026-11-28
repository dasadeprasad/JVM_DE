
select * from products;
select * from customers;
select * from sales;

-- Task 1: Display sales with customer and product details.
-----  Inner join query 

SELECT 
    s.sale_id,
    c.customer_name,
    c.city,
    p.product_name,
    p.category,
    s.qty,
    s.amount,
    s.sale_Date
FROM
    Sales s
        INNER JOIN
    customers c ON s.customer_id = c.customer_id
        INNER JOIN
    products p ON p.product_id = s.product_id;
-- ------------ Displays only matching records from all three tables.


-- Task 2: Display all customers, including customers who haven't purchased anything.
-- LEFT JOIN

SELECT
    c.customer_id,
    c.customer_name,
    c.city,
    s.sale_id,
    s.amount
FROM customers c
LEFT JOIN sales s
    ON c.customer_id = s.customer_id;
-- Purpose: Returns all customers, even if they have no sales records.   
  
  
-- Task 3: Display all products, including products that haven't been sold.
 -- RIGHT JOIN
 
 SELECT 
    p.product_name,
    p.category,
    p.price,
    s.amount,
    s.qty
 FROM sales s
 RIGHT JOIN products p
 ON s.product_id=p.product_id;
-- Returns all products, even if they don't have matching sales.    
    


-- Task 4: Find sales greater than 1000.
SELECT
	c.customer_name,
    p.product_name,
    s.amount,
    s.qty
FROM sales s
JOIN customers c
ON c.customer_id=s.customer_id
JOIN products p
ON s.product_id=p.product_id
WHERE Amount >= 1000;

-------------- ooutput -------------------------
--  customer_name  product_name amount Qty
--     Amit	     Wireless Mouse	1200.00	3
--    Ankit	       Webcam HD	2800.00	5
--    Priya	 Mechanical Keyboard	3500.00	1  



-- Task 5: Find Electronics sales only.
SELECT
    c.customer_name,
    p.product_name,
    p.category,
    s.amount
FROM sales s
JOIN customers c
    ON s.customer_id = c.customer_id
JOIN products p
    ON s.product_id = p.product_id
WHERE p.category = 'Electronics';
-- output----------------------------------
-- Amit	Wireless Mouse	Electronics	1200.00
-- Ankit	Webcam HD	Electronics	2800.00


-- Task 6: Find sales from the city-mumbai between 2025 and 2026.

SELECT 
	c.customer_name,
    c.city,
    p.product_name,
    s.qty,
    s.amount,
    s.sale_date
FROM sales s
 JOIN customers c
 ON s.customer_id=c.customer_id
 JOIN products p
 ON p.product_id=s.product_id
WHERE c.city='Mumbai'
AND s.sale_date BETWEEN 
'2025-01-01' AND '2026-01-01';

-- -- output
-- Amit	Mumbai	Wireless Mouse	3	1200.00	2025-01-20


-- imp
-- Task 7: Calculate total sales by city
SELECT
	c.city,
    SUM(s.amount) as Total_Revenue
FROM sales
  JOIN sales s
  JOIN customers c
  ON s.customer_id=c.customer_id
GROUP BY c.city
ORDER BY Total_Revenue desc;
-- Calculates total revenue generated from each region.
    
-- Task 8: Calculate total quantity and revenue by product.
SELECT
	p.product_name,
    SUM(s.qty)  AS Total_units,
    SUM(s.amount) AS Total_Sales
FROM sales s
JOIN products p
ON s.product_id=p.product_id
GROUP BY p.product_name;


-- Task 9: Find regions where total sales exceed 50,000.
SELECT
    c.city,
    SUM(s.amount) AS total_sales
FROM sales s
JOIN customers c
    ON s.customer_id = c.customer_id
GROUP BY c.city
HAVING SUM(s.amount) > 50000;

-- Task 10: Calculate sales by region and product category.
SELECT
    c.city,
    p.category,
    SUM(s.amount) AS total_sales,
    SUM(s.qty) AS total_quantity
FROM sales s
JOIN customers c
    ON s.customer_id = c.customer_id
JOIN products p
    ON s.product_id = p.product_id
GROUP BY c.city, p.category
ORDER BY c.city, total_sales ASC;


-- Foreign key setups  
ALTER TABLE sales
ADD CONSTRAINT fk_sales_product
FOREIGN KEY (product_id) REFERENCES products(product_id);

ALTER TABLE sales
ADD CONSTRAINT fk_sales_cust
foreign key(customer_id) references customers(customer_id);

----- 
SET SQL_SAFE_UPDATES = 0;
UPDATE sales
SET product_id = CASE LOWER(TRIM(product_name))
    WHEN 'laptop' THEN 1
    WHEN 'monitor' THEN 2
    WHEN 'headphones' THEN 3
    WHEN 'desk chair' THEN 4
    WHEN 'standing desk' THEN 5
    WHEN 'docking station' THEN 6
    WHEN 'mobile' THEN 7
    WHEN 'mouse' THEN 8
    WHEN 'smartphone' THEN 9
    WHEN 'webcam' THEN 10
    WHEN 'keyboard' THEN 11
    WHEN 'smartwatch' THEN 12
    WHEN 'tablet' THEN 13
END
WHERE product_id IS NULL;  
    

