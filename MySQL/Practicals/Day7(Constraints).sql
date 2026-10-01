
-------- SQL Data Types

create table NumericPractice(id int,eventid bigint,salary decimal(5,2));
desc NumericPractice;



--------- JSON
create table product(productid bigint,name varchar(90),attributes json); 
desc product;
insert into product values(1,"iPhone",'{"brand":"apple","price":90000}');
select *from product;
insert into product values(2,"Z-FOLD-8 ",'{"brand":"Samsung","price":190000}');
select *from product;


------- Data Integrity Constraints

-- NOT NUll / UNIQUE / Primary Key / Check

create table EMp(Empid int primary key,EmpName varchar(90) unique ,salary decimal(6,2)Check(salary>1000),
age int Check(age >=18), address char(90) not null);

desc EMp;
insert into EMp values(1,'ANI',2550.00,29,'pune');
insert into EMp values(2,'Sam',5555.5,27,'Solapur');
insert into EMp values(3,'Ram',5555.5,17,'Solapur');
select * from EMp;









