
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


----------- Joins

select * from course inner join student on course.courseid=student.courseid;
or
select student.stdid,course.courseid,student.stdname,course.courseName from course 
inner join student on course.courseid=student.courseid

----------- EX
create table empBasic(EmpID int primary key, EmpName varchar(90) unique);
desc empBasic;
insert into empBasic values(101,'Shantanu'),(102,'OM'),(103,'Tejas'),(104,'Rahul');
select *from empBasic;

create table EmpDetails(PAN varchar(10) primary key, Salary int, EmpID int unique);
desc EmpDetails;
insert into EmpDetails values('ABCD',5000,101),('DGFC',7000,102),('OPKL',6000,103),('MNGH',3000,104);
select * from EmpDetails;

select empBasic.EmpId,empBasic.empName,EmpDetails.PAN,empdetails.Salary from empbasic
inner join empdetails on empBasic.EmpId=empdetails.EmpID;