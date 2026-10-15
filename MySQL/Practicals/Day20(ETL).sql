---- ETL 
#select * from car_data;

#Extraction
create table c1 as select * from  car_data limit 25; 

#staging
select * from c1;

#Transformation
select id,upper(brand) as Brand,model,price from c1;

#dups check
select count(id),brand,price from c1
group by brand,price
having count(id)>1;

#Loading
create table finalData as 
select id,upper(brand) as Brand,model,price
from c1;

select * from finalData;     


---------ELT

#Extraction
create table c1 as select * from  car_data limit 25; 

#Loading
create table finalData as 
select id,upper(brand) as Brand,model,price
from c1;

#Transformation
select id,upper(brand) as Brand,model,price from c1;


##
select * from car 
where id is null or Brand is null or model is null or Color is null or 
Price is null or 'Condition' is null ;

create table finData as
select id,upper(Brand),upper(Model),upper(color),upper('condition'),Price 
from car;

select *from findata;


--------------- Batch

select * from empman;

create table empman1 (Empid int,Empname varchar(100),ManagerID int);

#Full loading
insert into empman1 select * from empman; 