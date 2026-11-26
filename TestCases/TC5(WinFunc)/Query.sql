select * from sales;

-- Using Sales table for TC5

-- Step 1: Extract Time-Series Data

SELECT 
    sale_date,
    amount
FROM Sales
WHERE sale_date >= '2025-01-01' -- Optional date filter
ORDER BY sale_date ASC;

-- OR

SELECT 
	DATE_FORMAT(sale_date, '%y-%m') AS sales_month,
    COUNT(sale_id) AS total_transactions,
    SUM(amount) AS daily_total_sales,
    ROUND(AVG(amount),2) as Avg_transaction_val
    FROM sales
    GROUP BY sales_month
    ORDER BY sales_month;
    
    
 -- Step 2: Calculate daily average sales using AVG()
 
SELECT
    sale_date,
    ROUND(AVG(amount),2) AS daily_average_sales
FROM sales
GROUP BY sale_date
ORDER BY sale_date;
 
 
-- Calculate total daily sales
SELECT 
 sale_date,
 SUM(amount) as total_Sales
 from sales
 GROUP BY sale_date
 ORDER BY sale_date;
 
 -- STEP 3 Use LAG() for trend analysis
 -- LAG() fetches the previous row's value.

SELECT sale_date,
SUM(amount) AS daily_sales,

LAG(SUM(amount)) Over 
(ORDER BY sale_date) AS Prev_day_sales

FROM sales
GROUP BY sale_date
ORDER BY sale_date;


-- Step 4: Calculate sales growth or decline

WITH Daily_Sales AS(
  SELECT 
	sale_Date,
	SUM(amount) as total_Sales
  FROM Sales
  GROUP BY sale_date
 )
 SELECT 
	sale_date,
    total_sales,
	LAG(total_sales) OVER 
    (ORDER BY sale_date) AS previous_Sales,
    
    total_sales - LAG(total_sales) OVER
    (ORDER BY sale_date) AS sales_diffr
    
FROM Daily_Sales;


-- Step 5: Use LEAD() for future comparison

WITH daily_sales AS (
 SELECT
	sale_date,
	SUM(amount) as total_Sales
	FROM sales
	GROUP BY sale_date)
 
 SELECT 
	sale_date,
	total_Sales,
    LEAD (total_Sales) OVER
	(ORDER BY sale_date)  as Next_day_sales  
	FROM daily_Sales;
    

 -- Step 6: Identify sales trends
 
 WITH daily_sales AS
 (
  SELECT 
	sale_Date,
    SUM(amount) AS Total_Sales
    from sales
    GROUP BY sale_date
),
Trend AS
	(
    SELECT 
		sale_date,
		total_sales,
		LAG(total_Sales) OVER
			(ORDER BY sale_date)
            AS Previous_Sales
    FROM daily_sales
    )
 SELECT 
	sale_date,
    total_sales,
    previous_sales,
    CASE
		WHEN previous_sales is NULL THEN 'No Previous Data '
        WHEN total_Sales > previous_sales THEN 'Sales Increased!'
        WHEN total_Sales < previous_Sales THEN 'Sales Decreased!'
        ELSE 'No Change'
    END AS Sales_Trend
  FROM Trend;  
 
    
    
    
	
	
    
    
    