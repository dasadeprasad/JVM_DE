-- ------------------ QUERY ------------------------------------------

USE `tc2(start schema)`;

SELECT 
  t.year,t.quarter, 
  r.region_name,r.city,
  p.product_name, p.unit_price AS Historical_unit_price ,
  SUM(f.quantity_sold) AS total_units,
  SUM(f.total_amount) AS total_revenue
FROM fact_sales f
JOIN dim_time t ON f.time_id=t.time_id
JOIN dim_reg r ON f.region_id=r.region_id
JOIN products p ON f.product_sk=p.product_sk
GROUP BY t.year, t.quarter, r.region_name, r.city,
  p.product_name, p.unit_price;

  
select * from fact_sales;