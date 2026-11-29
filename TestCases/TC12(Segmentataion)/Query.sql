select * from sales;
select * from customers;


-- Task 1 : RFM 
-- Recency, Frequency, Monetary 

SELECT 
	c.customer_id,
    c.customer_name,
    DATEDIFF('2026-01-11',MAX(s.sale_date)) AS Recency,
    COUNT(s.sale_id) AS Frequency,
    COALESCE(SUM(s.amount),0) AS Monetary
 FROM customers c
 LEFT JOIN sales s
 ON c.customer_id=s.customer_id
 GROUP BY 
 c.customer_id,
 c.customer_name;
    
    
 -- Task 2
 -- Segment customers into groups.
 
 WITH RFM AS (
 SELECT 
	c.customer_id,
    c.customer_name,
    DATEDIFF('2026-01-11',MAX(s.sale_date)) AS Recency,
    COUNT(s.sale_id) AS Frequency,
    COALESCE(SUM(s.amount),0) AS Monetary
 FROM customers c
 LEFT JOIN sales s
 ON c.customer_id=s.customer_id
 GROUP BY 
 c.customer_id,
 c.customer_name
 )
 SELECT *,
  CASE
   WHEN Frequency=0 THEN 'No Purcahse'
   
   WHEN Recency <=30
    AND Frequency >=2
    AND Monetary >=5000
   THEN 'Champions'
   
   WHEN Recency <=30
   AND Frequency >=2
   THEN 'Loyal Customers'
   
   WHEN Recency between 31 and 90
   THEN 'At Risk'
   
   WHEN Recency > 90
   THEN 'Lost Customers'
  
  ELSE 'Potential_customers'
END AS Customer_Segment
FROM RFM;


-- Task 3 
-- Score 5 = Best performance | Score 1 = Lowest performance.

WITH RFM AS (
    SELECT
        c.customer_id,
        c.customer_name,
        DATEDIFF('2026-11-29', MAX(s.sale_date)) AS Recency,
        COUNT(s.sale_id) AS Frequency,
        SUM(s.amount) AS Monetary
    FROM sales s
    JOIN customers c 
    ON c.customer_id=s.customer_id
    GROUP BY customer_id, customer_name
),
RFM_SCORES AS (
    SELECT *,
        NTILE(5) OVER (ORDER BY Recency DESC) AS R_Score,
        NTILE(5) OVER (ORDER BY Frequency ASC) AS F_Score,
        NTILE(5) OVER (ORDER BY Monetary ASC) AS M_Score
    FROM RFM
)
SELECT *,
    CONCAT(R_Score,'-', F_Score,'-',M_Score) AS RFM_Score
FROM RFM_SCORES
order by customer_id;																									

