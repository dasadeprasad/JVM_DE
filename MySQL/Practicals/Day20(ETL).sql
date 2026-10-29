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



-------------- Batch processing

#rename table emp3 to EmpMan;
select * from empMan;
insert into empman values(125,'Ram',102)

create table empman1 (Empid int,Empname varchar(100),ManagerID int);

#Full loading
insert into empman1 select * from empman; 

select * from empman1;



------------------- trigger
select * from emp;

#history table created
create table History(empid int not null, message varchar(100));

# Insert After trigger created 
delimiter //
create trigger insertdata after insert on emp
for each row
begin
insert into history values(new.empid,'Data Inserted');
end //
delimiter ;


# insert before trigger created 
delimiter //
create trigger BefInsert Before insert on emp
for each row
set new.empname=upper(new.empname);
end //
delimiter ;


#data insert and checking
insert into emp values(3,'jatin',4500,26,'pune');
insert into emp values(4,'EMb',3500,22,'pune');
insert into emp values(5,'DB',6500,28,'mumbai');
insert into emp values(6,'ram',8500,28,'mumbai');

select * from history;
select * from emp;

#
delimiter //
create trigger insertdata before delete on emp
for each row
begin if old.empid=1 then set message_text='Data Deleted'
#endif
#end //
delimiter ;
