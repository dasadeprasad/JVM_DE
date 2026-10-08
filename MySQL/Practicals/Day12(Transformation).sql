
---------------------- Transformation ------------------------------------

---- length
select order_id,orderName,length(orderName) as lengthorder from salesorder 
where length(ordername)>7 ;

---- specific 
select ordername,substring(ordername,1,3)as first3 from salesorder;

------  - upper / lower / trim 

select * from salesorder;
select order_id,orderName,upper(orderName) as NameUpper from salesorder;
select order_id,orderName,Lower(orderName) as LowerUpper from salesorder;

select trim('  aditya    ')as Cleaned;
select rtrim('    aditya    ')as Cleaned;
select ltrim('  aditya    ')as Cleaned;

------ trim
select order_id,orderName,upper(trim(orderName)) as cleanData from salesorder;

----- concat
select order_id,orderName,concat('Order-',orderName) as cleanData from salesorder;

-- length
select order_id,orderName,length (orderName) as cleanData from salesorder;

select order_id,orderName,length (orderName) as LengthOrder from salesorder
where length(ordername)>6;

-- substring
select order_id, substring(orderName,1,3)
as firstChars
from salesorder;

select id,substring(brand,1,3)
as firstcharS
from car_data;
 

----- REPLACE
SELECT order_id,replace(OrderName, 'mobile','Mobile') as updated,
replace(OrderName, 'desktop','Desktop') 
as Updated
FROM salesorder;

-------- numeric functions

---- round
select round(9.8345,2) as Rounddata;

-- ceil
select order_id,orderName,amt,ceil(amt/1000) as rounddata
from salesorder;
 
-- floor
select order_id,orderName,amt,floor(amt/1000) as rounddata
from salesorder;


------ date time

-- now()
select now();

select order_id,now() as DateTime
from salesorder;

-- current_date()
select order_id,orderName,current_date() as Date
from salesorder;

-- date_add()
select date_add('2026-10-01', interval 15 day) as DateAft15;

-- date_sub()
select date_sub('2026-10-16', interval 10 day) as Day_10;

select date_sub(current_date(),interval 10 day) as 10Days;
 
-- datediff

select datediff('2026-09-25',now()) as Diff; 

-- extract

select extract(year from now()) as year;
select extract(month from now()) as month;
select extract(second from now()) as seconds;
