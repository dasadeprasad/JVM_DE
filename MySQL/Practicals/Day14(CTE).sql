---------- Common table expression (CTE) ------------------
# It is a temporary named resultset that you define at the begining of a sql statement

select * from salesorder;

with laptopdata as
(select * from salesorder where orderName='Laptop')
select * from laptopdata;

or

select * from (
select * from salesorder where orderName='Laptop')
as laptopdata;


----- types of CTE --> 
#1.Non-Recursive 
#2.Recursive 

#1-
with laptopdata as
(select * from salesorder where orderName='Laptop')
select *from laptopdata where amt>5600;

# Multiples CTE'

with totalAmt as
(select * from salesorder where orderName='Laptop'),
mobiledata as 
(select * from salesorder where orderName='Mobile')
#select sum(amt) from totalAmt;
select * from totalAmt
union all
select * from mobiledata; 

#
with CTE as(
select amt,orderName from salesorder)
select sum(amt) aa,orderName bb  from CTE
group by ordername;

# cardata

select * from car_data;

with cardata as
(select * from car_data)
select brand,price from cardata
group by brand,price;


#2 -

with recursive num as 
(
select 1 as n
union all
select n+1
from num where n<5
)
select * from num;


WITH recursive R AS 
(SELECT 105 AS ORDER_ID
UNION ALL
SELECT ORDER_ID+1 
FROM  R
WHERE ORDER_ID<107)
SELECT *FROM R;
 
#case study

with cleanData as 
(select * from salesorder where amt>0),
summary as 
(select orderName,sum(amt) as totalSale 
from cleandata group by orderName)
select * from cleandata;

