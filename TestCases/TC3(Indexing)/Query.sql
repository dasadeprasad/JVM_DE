
CREATE TABLE Sales(
Sale_id INT AUTO_INCREMENT PRIMARY KEY,
customer_id INT NOT NULL,
product_name VARCHAR(50) NOT NULL,
sale_date date NOT NULL,
amount decimal(10,2) NOT NULL,
INDEX date_amount (sale_date,amount) -- Composit Index created while table creation.	 
);

-- OR
-- Creating Simple index on the date column to speed up grouping and filtering
-- create INDEX index_date on Sales(sale_date);


desc Sales;

INSERT INTO Sales (customer_id,product_name,sale_date,amount)
VALUES 
-- 2025 Data
(101, 'Laptop', '2025-01-15', 55000.00),
(102, 'Mouse', '2025-01-20', 1200.00),
(103, 'Keyboard', '2025-02-10', 3500.00),
(104, 'Monitor', '2025-03-05', 18000.00),
(101, 'Headphones', '2025-04-12', 4500.00),
(105, 'Webcam', '2025-05-18', 2800.00),
(106, 'Desk Chair', '2025-07-22', 12500.00),
(107, 'Standing Desk', '2025-10-09', 24000.00),
(108, 'Docking Station', '2025-11-30', 8500.00),
-- 2026 data
(109, 'Laptop', '2026-01-11', 58000.00),
(110, 'Tablet', '2026-02-14', 22000.00),
(111, 'Monitor', '2026-04-19', 19500.00),
(112, 'Smartphone', '2026-07-08', 45000.00),
(113, 'Smartwatch', '2026-10-25', 15000.00);

select * from Sales;


-- Using INDEX    
SELECT MONTH(sale_date) AS month, SUM(amount) AS total_sales
FROM sales
WHERE sale_date >= '2026-01-01' -- Uses idx_sale_date!
GROUP BY month;    
    

-- Sales By Months

SELECT 
	YEAR(Sale_date) as Year,
    MONTH(Sale_date) as Month,
    COUNT(sale_id) as total_orders,
    SUM(amount) AS Total_Sales
FROM Sales
GROUP BY year,month
HAVING Total_sales>5000;    


-- Sales By Quarterly

SELECT
YEAR(sale_date) AS Year,
QUARTER(sale_date) AS Quarter,
 COUNT(sale_id) as total_orders,
SUM(amount) as total_sale
from Sales
group by Year,Quarter 
HAVING total_sale > 68000;
    
-- Sales By Year

SELECT
YEAR(sale_date) as Year,
COUNT(sale_id) as total_orders,
SUM(amount) as total_sales
from Sales
GROUP BY year
HAVING total_sales>100000;



 -- Monthly using DATE_FORMAT
 -- Monthly Sales Report (Filtering months with revenue ≥ 10000)
 SELECT 
    DATE_FORMAT(sale_date, '%Y-%m') AS sales_month,
    COUNT(sale_id) AS total_orders,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY sales_month
HAVING total_revenue >= 10000
ORDER BY sales_month ASC;
 
 
-- Quarterly Sales Report (Filtering quarters with revenue ≥  20,000)
SELECT 
    YEAR(sale_date) AS sales_year,
    CONCAT('Q', QUARTER(sale_date)) AS sales_quarter,
    COUNT(sale_id) AS total_orders,
    SUM(amount) AS total_revenue
FROM sales
GROUP BY sales_year, QUARTER(sale_date)
HAVING total_revenue >= 20000
ORDER BY sales_year ASC, QUARTER(sale_date) ASC;


-- Yearly Sales Report (Filtering years with at least 5 orders)
 
 SELECT 
    YEAR(sale_date) AS sales_year,
    COUNT(sale_id) AS total_orders,
    SUM(amount) AS total_revenue,
    ROUND(AVG(amount), 2) AS avg_order_value
FROM sales
GROUP BY sales_year
HAVING total_orders >= 5
ORDER BY sales_year ASC;

 
----- INDEX USE -----------

EXPLAIN SELECT DATE_FORMAT(sale_date, '%Y-%m') AS month, SUM(amount)
FROM sales
GROUP BY month;

