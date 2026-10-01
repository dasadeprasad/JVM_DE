
------------ SUper key \ composite key \ candidate key \ 

create table JVMEmp(empid int primary key,PAN varchar(10) unique); 
desc JVMEmp;
insert into JVMEmp values (101,'ABCDEFGHIJ'),(102,'ABDCDHAJSK'); 
select * from JVMEmp;

create table JVMEmp2(empid int ,PAN varchar(10),primary key(empid, PAN));
desc JVMEmp2;

create table course(courseid int primary key,courseName char(80));
desc course;

insert into course values(2,'BCS');
select *from course;


------------ Foreign Key

create table student(Stdid int primary key,stdName char(90),courseid int,
foreign key(courseid) references course(courseid));

desc student;
insert into student values(1,'Prasad',1);
insert into student values(2,'Aditya',2);
insert into student values(3,'Sam',3);
select *from student;

