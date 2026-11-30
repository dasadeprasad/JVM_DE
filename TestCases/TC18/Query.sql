
Create database TC18;

-- 1. Create a partitioned sales table (partitioned by year)

CREATE TABLE Sales(
			Sale_id BIGINT auto_increment ,
            Sale_date DATE NOT  NULL,
            Region varchar(50) NOT NULL,
            category varchar(50) NOT NULL,
            Amount decimal(10,2) NOT NULL,
            PRIMARY KEY (Sale_id, Sale_date))
            
            PARTITION BY RANGE(YEAR(sale_date))
            (
            PARTITION P2025 VALUES LESS THAN (2026),
            PARTITION P2026 VALUES LESS THAN (2027),
            PARTITION PFuture values less than maxvalue
            );

desc sales;


-- Creating a composite index 
CREATE INDEX idx_sales_agg
ON Sales (Sale_Date,Region,category,amount);

show indexes from sales;


-- Inserting data
INSERT INTO Sales (Sale_date, Region, category, Amount) VALUES
('2025-05-10', 'North', 'Electronics', 1200.50),
('2025-08-22', 'South', 'Furniture', 850.00),
('2026-02-14', 'North', 'Electronics', 2300.00),
('2026-03-19', 'North', 'Clothing', 450.75),
('2026-07-05', 'South', 'Electronics', 1750.25),
('2026-09-11', 'West', 'Furniture', 3100.00);

--
select* from sales;

-- Run the Complex Aggregation Query

SELECT 
	region,
    category,
    COUNT(sale_id) as Total_orders,
    SUM(AMOUNT) as Total_revenue
From Sales
WHERE sale_Date BETWEEN '2026-01-01' AND '2026-12-31'
GROUP BY region,category with rollup;


-- Verify Optimization with EXPLAIN
EXPLAIN
SELECT Region, category, SUM(Amount)
FROM Sales
WHERE Sale_date BETWEEN '2026-01-01' AND '2026-12-31'
GROUP BY Region, category;