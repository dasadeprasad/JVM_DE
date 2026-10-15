----------- If else

delimiter //
 create procedure ifpro21 ()
 begin 
 declare carprice decimal (10,2);
 set carprice=15000;
 if carprice>10000 then
 select "expensivecar" as message;
 end if;
 end //
 delimiter ;
 call ifpro21();
 
 ----
 
 create procedure ifpro21 ()
 begin 
 declare carprice decimal (10,2);
 set carprice=15000;
 if carprice>10000 then
 select "expensivecar" as message;
 end if;
 end //
 delimiter ;
 call ifpro21();
select brand,price,if(price>10000,'expensive','affordable')as pricestatus from car;

---
select * from car;

select id,brand,model,mileage,
if (mileage>10000,'Bad','Good') as Mileage_D 
from car;


---

delimiter //
create procedure carprice()

begin 
declare carprice decimal(10,2);
select price into carprice from car where id =50;
if carprice>60000 then
select 'expensive' as result;
else 
select 'cheap' as result;
 end if;
 end //
 delimiter ;
 
 call carprice();
 
 -----------
 
delimiter //
create procedure cp()
begin 
declare cp decimal(10,2);
select price into cp from car where id =120;
if cp>60000 then
select 'expensive' as result;
elseif cp>50000 then
select 'average' as result;
else 
select 'cheap' as result;
 end if;
 end //
 delimiter ;
 
 call cp();
 
--------- if else in select

select id,brand,model,price,
if (price>50000,'expensive',if(price >40000,'affordable','cheap'))as pricestatus
from car_data;


------- looping 

DELIMITER //
CREATE procedure cp1()
begin
declare i int default 1;
while i<=5 do
select i as number;
set i=i+1;
end while ;
 end //
 DELIMITER ;

CALL CP1();

--------------- Recursive

with recursive loopex as (
select 1 as i 
union all 
select i+1 from loopex
where i<400 )
select car.id,car.brand,car.price from loopex join car on loopex.i=car.id;





 delimiter //
create procedure cp2()
begin 
 declare i int default 1;
 declare carbrand varchar(100);
 while i<=2 do
 select brand into carbrand from car where id=i;
 select i as carid ,carbrand as brand;
 set i=i+1;
 end while;
 end //
 delimiter ;
 
 CALL cp2();
#or
DELIMITER //
CREATE PROCEDURE cp2_optimized()
BEGIN 
    -- Gets both records instantly in a single result set
    SELECT id AS carid, brand 
    FROM car 
    WHERE id BETWEEN 10 AND 50;
END //
DELIMITER ;

CALL cp2_optimized();