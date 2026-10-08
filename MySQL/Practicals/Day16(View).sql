---------- View 

select * from car_data;
create view cardata as select id,brand from car_data limit 2;
select * from cardata;

create view carcpomplex1 as select id,avg(Price) 
from car_data 
group by id,brand;

desc carcpomplex1;
select * from carcpomplex1;


create view join1 as 
select s1.emp_name,s2.emp_name as ManagerName 
from emp3 as s1
left join emp3 as s2 on s1.manage_id=s2.emp_id;

select * from join1;

----- 2 types of views - 

CREATE TABLE cardata1 AS
SELECT
Brand,
AVG(price) AS AVG_PRICE,
SUM(price) AS Total_Price,
COUNT(*) AS Total_Count
FROM car_data
GROUP BY Brand;

select * from cardata1;

create table cardata2 as
select Brand,count(Model) as Model_Count 
from car_data 
group by brand;

select * from cardata2;


CREATE VIEW sales_view 
AS SELECT ordername,SUM(amt) as total_amount_collected 
FROM salesorder group by ordername;

SELECT * FROM sales_view;
