---- Aggregation and grouping

select * from employee;
select sum(emp_id) as TOTAL_EMP from employee;
select min(salary) as MIN_Salary  from employee;
select max(salary) as MAX_Salary from employee;
select avg(salary) as AVG_Salary from employee;
select count(emp_id) as COUNT from employee;


select sum(emp_id) as TOTAL_EMP,min(salary) as MIN_Salary,
 max(salary) as MAX_Salary,avg(salary) as AVG_Salary,
 count(emp_id) as COUNT from employee;
	

--------- Group By
 
#Q. find avg sales price of each product ----
 
select * from salesorder;
 
select orderName,avg(amt) from salesorder
group by orderName;


SELECT 
    brand, 
    model_year, 
    MAX(daily_usage_hours) AS Daily_Use 
FROM 
    laptop_data 
GROUP BY 
    brand, 
    model_year;

------- imporing from CSV

select * from laptop_data;

SELECT
 brand,sum(daily_usage_hours) as DailyHours,
 MAX(daily_usage_hours) as max_hours,
 MIN(daily_usage_hours) as min_hours,
 AVG(daily_usage_hours)as avg_hours,
 COUNT(daily_usage_hours) as total_batter_hours 
 FROM laptop_data 
 group by brand;

select brand , sum(price) as Total_Order, avg(price) avg_amt,
min(price) as Min_amt,max(price) as Max_amt,count(ID) as Order_count
from car_data
group by brand;

------------------------------------------------

select count(distinct(brand)) from car_data;

----------- Having 

select *from laptop_data;

select brand ,sum(daily_usage_hours) as total_Hours from laptop_data
group by brand 
having sum(daily_usage_hours)>50;

---------------------------------------------

select *from car_data;

SELECT 
brand,Model,sum(mileage) as Mileage,count(*) as COUNT
FROM car_data
group by brand,model
having sum(mileage)>90000;

####

SELECT 
    brand,
    SUM(mileage) AS Mileage
FROM 
    car_data
GROUP BY 
    brand
HAVING 
    SUM(mileage) > 90000;


######
    
SELECT 
brand,Year,AVG(price) AS Avg_Price,
COUNT(*) AS Total_Cars
FROM car_data
WHERE Year > 2000
GROUP BY 
    brand,
    Year;
    