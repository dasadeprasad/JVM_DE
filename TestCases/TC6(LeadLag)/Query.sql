
-- We will calculate:
-- 1. Previous month's sales.
-- 2. Month-over-month (MoM) growth.
-- 3. Previous year's sales.
-- 4. Year-over-year (YoY) growth.
-- 5. Sales increase or decrease trends.

-- Step 1: Extract sales data

SELECT * from sales;

-- Step 2: Calculate monthly sales

SELECT 
	YEAR(sale_Date) as Year_sales,
    month(sale_date) AS Month_sales,
    SUM(amount) as total_sales,
    SUM(qty) AS total_qty
    from sales
    group by year(sale_date),month(sale_Date)
    order by Year_Sales,Month_sales ;
    
-- Step 3: Calculate previous month's sales using LAG()

WITH monthly_sales AS
(
	SELECT 
		year(sale_Date) as Year_sale,
        month(sale_date) as Month_sale,
        SUM(amount) AS total_sales
        From sales
        GROUP by 
        Year(sale_Date),
        month(sale_Date)
)        
SELECT 
	Year_sale,
    month_sale,
    total_sales,
		LAG(total_Sales) OVER
		 (ORDER BY year_sale,month_Sale)
		AS Previous_Month_sales
       FROM Monthly_sales;
       
       
-- --  Step 4: Calculate Month-over-Month (MoM) growth

WITH monthly_sales AS (
    SELECT 
        YEAR(sale_Date) AS Year_sale,
        MONTH(sale_Date) AS Month_sale,
        SUM(amount) AS total_sales,
        SUM(qty) AS total_qty
    FROM sales
    GROUP BY YEAR(sale_Date), MONTH(sale_Date)
),
Sales_comparison AS (
    SELECT 
        Year_sale,
        Month_sale,
        total_sales,
        total_qty,
        LAG(total_sales) OVER (ORDER BY Year_sale, Month_sale) AS Previous_month_sales
    FROM monthly_sales
)
SELECT 
    Year_sale,
    Month_sale,
    total_sales,
    total_qty,
    Previous_month_sales,
    ROUND(
        ((total_sales - Previous_month_sales) / NULLIF(Previous_month_sales, 0)) * 100.0, 
        2
    ) AS MoM_Growth_Percentage
FROM Sales_comparison
ORDER BY Year_sale, Month_sale;


-- -- Step 5: Calculate Month-over-Month (YoY) growth

WITH yearly_sales AS
(
	SELECT 
		year(sale_Date) as Year_sale,
        SUM(amount) AS total_sales,
        SUM(qty) AS total_qty
        From sales
        GROUP by Year(sale_Date)
),        
Sales_comparison AS
(
SELECT
	Year_sale,
    total_sales,
	total_qty,
		LAG(total_Sales) OVER
		 (ORDER BY year_sale)
		 AS Previous_year_sales
FROM yearly_sales
)
SELECT 
	year_sale,
	total_sales,
    total_qty,
	Previous_Year_sales,
		ROUND(
			((total_Sales - previous_year_sales)
			/NULLIF (previous_year_sales,0))*100
            ,2) 
            AS YoY_Growth_Percentage
FROM Sales_comparison;
       
     
       