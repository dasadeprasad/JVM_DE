use jvm_mysql;

delimiter //
create procedure totalamount()
begin
declare i int default 1;
declare carprice decimal(10,2) default 0;
declare totalprice decimal(12,2) default 0;
while i<=50 do
select price into carprice  from car
where id=i;
set totalprice=totalprice+carprice;
set i=i+1;
end while ;
select totalprice as totalprice ;
end //
delimiter ;

call totalamount();


----- Repeat------

DELIMITER //
CREATE PROCEDURE totalamount1()
BEGIN
    DECLARE i INT DEFAULT 1; -- initialization
    
    REPEAT
        SELECT id, brand, price FROM car WHERE id = i;
        SET i = i + 1;
    UNTIL i > 5
    END REPEAT;
END //
DELIMITER ;

call totalamount1();


--------- #loop ------------

delimiter //
create procedure loopex()
begin
declare i int default 1;
cardata:loop
if i>15 then 
leave cardata;
end if;
select id,brand from car where id=i;
set i=i+1;
end loop cardata;
end //
delimiter ;

call loopex();

select * from cardataa;


#Q
#calculate the total price of the cars with id1 through 4 using a loop
delimiter //
create procedure loopex1()
begin
declare i int default 1;
declare increase int default 5;
cardata:loop
if i>4 then 
leave cardata;
end if;
select id,brand,price+price*increase/100 as newprice from car where id=i;
set i=i+1;
set increase=increase+5;
end loop cardata;
end //
delimiter ;
#it is mainly used with the cursor and it is used when you want to process each row individually

call loopex1();

-------------- OLAP / OLTP


select * from car_data;

select brand,avg(price) as avg1
 from car_data group by brand order by avge desc;

-----
select model,brand,max(price) as MaxPrice
from car_data
group by model,brand 
order by MaxPrice;

-----
create table car20 select * from car_data limit20;
select * from car20;


------
create table car_Inventory as
select  brand, year, count(id) as Total_Cars,
sum(price)as total_price 
from car20 
group by brand;