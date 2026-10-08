----- indexing types

--- NORMAL iNDEX
 select * from empdata;
 create index myindex on empdata(empid);
 show index from empdata;
 
 --- UNIQUE INDEX
create unique index UniqueIndex on empdata(empid);

--- COMPOSIT INDEX
CREATE INDEX MYiNDEX on emp3(emp_id,emp_name);
 show index from emp3;
 
 
--- full text
create table emp4 (empid int primary key, email varchar(100) ,
comments varchar(90),fulltext(comments));
create unique index myinx2 on emp4(email);
 show index from emp4;

--- spatial index
create table emp4 (empid int primary key, email varchar(100) ,
position point not null ,spatial index myinx(position));

create unique index myind on emp4 (email);
 show index from emp4;
 
select * from emp4;

explain analyze
select * from empdata
where city='Pune';

--- corresponding index

create index Indx on empdata(empid,empname,salary);
show index from empdata;

explain analyze
select * from empdata
where empid=104;