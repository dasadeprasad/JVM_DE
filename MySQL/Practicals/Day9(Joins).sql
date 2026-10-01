
----------- Joins Day 1

select * from course
 inner join student on course.courseid=student.courseid;
or
select student.stdid,course.courseid,student.stdname,course.courseName 
from course 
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




--------------- Join Day 2 -------------------------

select *from student;
-- insert into student values(4,'Ram',1);
select *from course;


--------- Left join

SELECT s1.Stdid,s1.stdName,c1.courseName
FROM student as std LEFT JOIN course as cou on std.Stdid=cou.courseid;

------ Right Join
SELECT s1.Stdid,s1.stdName,c1.courseName
FROM student std RIGHT JOIN course as cou on std.Stdid=cou.courseid;



select std.std_id,std.std_name,cou.course from student as std
left join course as cou on cou.std_id=std.std_id
union
select std.std_id,std.stu_name,cou.course from student as std
 right join course as cou on cou.std_id=std.std_id;
 
 
 --------- Cross JOIN
 
 select * from student cross join course;
 
-- create table student1 ( stu_name varchar(40));
-- create table course1 (course varchar(10));
-- insert into student1 values('Akash'),('Mayur');
-- insert into course1 values('BCA'),('BE'),('MBA');
-- select *from student1 cross join course1;
 
 
 ---------- EX
 
 CREATE TABLE emp2 (
    emp_name VARCHAR(50),
    role VARCHAR(20)
					);
INSERT INTO emp2 VALUES ('Prasad', 'DE');
INSERT INTO emp2 VALUES ('Shantanu', 'DA');
INSERT INTO emp2 VALUES ('Tejas', 'DE');

 CREATE TABLE project (project_name VARCHAR(50));
INSERT INTO project VALUES ('BANKING');
INSERT INTO project VALUES ('E-COMM');
 

--------  self join

 CREATE TABLE emp3 (
	emp_id int,
    emp_name VARCHAR(50),
	manage_id int );
INSERT INTO emp3 VALUES (101, 'Raj', NULL);
INSERT INTO emp3 VALUES (102, 'Amit', 101);
INSERT INTO emp3 VALUES (103, 'Priya', 101);
INSERT INTO emp3 VALUES (104, 'Neha', 102);

select s1.emp_name,s2.emp_name as ManagerName 
from emp3 as s1
left join emp3 as s2 on s1.manage_id=s2.emp_id;


-------- Natural Join

 select * from student natural join course;


----------- EX - case study natural joiin
select * from student;
select * from product;

select s.Stdid,s.stdName,p.name
from student s
natural join product p;


-------------- left join case study


CREATE TABLE CUSTOMER (cid INT, custname VARCHAR(100));
insert into customer values(1,'Aditya'),(2,'Shantanu'),(3,'Prasad'),(4,'om');
select *from customer;

CREATE TABLE ORDERS (oid INT primary key , cid INT, amount INT );
insert into orders values(101,1,250),(102,1,350),(101,2,500),(101,3,650);
select *from orders;

select c.cid,custname from customer c 
left join orders o on c.cid=o.cid
where o.oid is null;