---------- Multiple rows
select * from car_data;

#find the cars that have the same year and price as land rover
select *from car_data where (Year,price) in (select Year,price from car_data 
where brand='land rover' );

#find the cars that have the same year and price as the car with id 2
select * from car_data where(Year,price)=(Select Year,price from car_data where id=1480);

#find the car that has the same year and price more than the car with id 2
select *from car where (year,price) > (select year,price from car where id=50);

#find the car that has the same year and price not more  than the car with id 2
select *from car where (year,price) < (select year,price from car where id=50);

#not equal to<>

#find the car that has the same year and price diffrent from  the car with id 2
select *from car where (year,price) <> (select year,price from car where id=50);


--------------------------------------------------------

#Find cars whose price is greater than the avg price of their brand
select c1.id,c1.brand,c1.price from car c1 where c1.price >
(select  avg(c2.price) from car c2 where c1.brand=c2.brand);

#find cars whose price is greater than the price of another car of the same brand

SELECT C1.ID,C1.BRAND,C1.PRICE FROM CAR C1 WHERE C1.PRICE > 
(SELECT (C2.PRICE) FROM CAR C2 WHERE C1.BRAND = C2.BRAND AND C1.ID != C2.ID);

# or

SELECT C1.ID, C1.BRAND, C1.PRICE 
FROM CAR C1 
WHERE C1.PRICE > ANY (
SELECT C2.PRICE FROM CAR C2 
WHERE C1.BRAND = C2.BRAND 
AND C1.ID <> C2.ID
);


create table car2 as (select * from car_data limit 50 );
select * from car2;

#Find cars whose Year is greater than the average year of thier own brand
SELECT c1.ID, c1.BRAND, c1.YEAR, c1.PRICE
FROM CAR2 c1
WHERE c1.Year > (
    SELECT avg(c2.Year)
    FROM CAR2 c2
    WHERE c2.BRAND = c1.BRAND
);

