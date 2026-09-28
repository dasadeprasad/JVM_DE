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



use jvm_mysql;

-- create table dmlPractice(id int,name char(20));
-- insert into dmlpractice(id,name) values (101,"jvm")
-- insert into dmlpractice values (102,"Sam"),(103,"Ram");
-- insert into dmlpractice (id) values (104);
-- insert into dmlpractice (name)values ("Shantanu");
-- select * from dmlPractice;
                                  
------------- INSERT 

create table dmlpractice12(id int auto_increment primary key,name char(90),joiningdate date);#autoincrent 
DESC DMLPRACTICE12;
INSERT INTO DMLPRACTICE12(NAME)VALUES('Prsad');
delete from DMLPRACTICE12 where name='Rahul';
-- select *From dmlpractice12;

-- create table dmlpractice3(id int auto_increment primary key,name char(90),
-- city char(90) default 'pune');#default value



----------- Update
select * from salesorder;
desc salesorder;
update salesorder set amt=amt+350 where order_id=1;
update salesorder set amt=amt+1500 where order_Name='laptop' and order_id=102 #condition using multiple column
update salesorder set orderName ='desktop' where order_id =3;
update salesorder set amt=45000 where orderName in ('desktop','laptop') #update specific values from the table

-- set SQL_safe_updates=0;


------------Delete
select * from dmlpractice;
delete from dmlpractice;



commit;
