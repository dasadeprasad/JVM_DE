
-------- Describe 

desc purchase;


-------- Alter

alter table purchase add address char(90);
alter table purchase add date after Price;
alter table purchase modify column address varchar(80);
alter table purchase add column city char(10);

alter table purchase change pdate PurchaseDate date;
or
alter table purchase rename column PurchaseDate to P_date;


----------- table Practice-------------

create table practice(emp_id int, empName char(90), salary int);
desc practice;
insert into practice values(101,'HariOm', 15000);
insert into practice(empName,salary) values ('Prasad',50000);
insert into practice(empName,salary) values ('Aditya',45000);
select* from practice;

----------- table SalesOrder-------------


 create table salesOrder(order_id int primary key,orderName char(50),amt int not null);
 desc salesorder;

 insert into salesorder values (02,'Mobile',25000);
 insert into salesorder values (03,'Mobile',35000);
 insert into salesorder values (04,'Laptop',50000);
 select * from salesorder;


----------- table Purchase -------------

 create table purchase (pid int primary key,Item char(80) not null,Price int);
insert into purchase values(101,'smartPhone',75000);
insert into purchase values(103,'TV',40000);
insert into purchase values(102,'Tab',25000);demo

select *from purchase;
commit;