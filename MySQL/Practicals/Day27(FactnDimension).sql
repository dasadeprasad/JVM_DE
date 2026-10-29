-------  fact and dimension table 


---  fact car table

create table factcar(inventoryid int auto_increment primary key,
carid int,carcount int,inventoryvalue decimal(10,2),mileage int);
insert into factcar(carid,carcount,inventoryvalue,mileage)
select id,1,price,mileage from car;

select *from factcar;

--------- dimension table

create table dimension_tbl
 (carid int auto_increment primary key ,brand varchar(20),model varchar(20),
 year int,color varchar(10) , conditions varchar(20));

insert into dimension_tbl select id,brand,model,year,color,`Condition` from car_data;
select * from dimension_tbl;

select brand,count(*) from dimension_tbl
group by brand;


------ Grain


CREATE TABLE GRAINFACT ( SNAPSHOT_DATE DATE  DEFAULT (sysdate()),
CARID VARCHAR(50), PRICE DECIMAL(10, 2), PRIMARY KEY (SNAPSHOT_DATE, carid));

desc grainfact;

insert  into grainfact values 
(current_date(), 1, 1060000), 
(current_date(), 2, 4500000), 
(current_date(), 3, 5500000) ;

select * from grainfact;

----- Surrogate Key - temporary key

create table SgKey(
carkey int auto_increment PRIMARY KEY, carid int);
 
 #or
 
 CREATE TABLE SURROGATE_TABLE
(CARID INT,  SURROGATE_KEY INT auto_increment PRIMARY KEY);
 
 select * from SgKey;

insert into SgKey(CARID) (SELECT ID FROM  CAR_DATA LIMIT 10);


--------------- Schema
--- start schema
select d.brand ,sum(f.salesamount)as finalsales from factcar f  
join dimcar d on f.carkey=d.carkey 
group by d.brand;


--- snowflake schema



