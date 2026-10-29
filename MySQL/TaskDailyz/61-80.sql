#61.Display the names of employees from department number 10 with salary 
greater than that of any employee working in other departments.

select ename,sal,deptno
from emp e
where deptno=10
and sal > any (select sal from emp where e.deptno<>deptno);

#or

select ename from emp
where deptno=10  and sal>(select max(sal) from emp where deptno<>10);


#63.Display the names of employees in Upper case.
select UPPER(ename) from emp;


#64. Display the names of employees in lower case.
select lower(ename) from emp;


#65. Display the name of employees in proper case.
select initcap(ename) from emp;


#66.Find out the length of your name using appropriate function.
select length('India') from dual;


#67.Display the length of all employees names.

select empname,sum(length(EMpname)) as Length 
from emp
group by empname;


#68.Display the name of the employee concatenate with EMP no.

select concat(empname,'--',empid) from emp;


#69.Use appropriate function and extract 3 characters starting from 2 characters from the following
string ‘Oracle’ i.e. the output should be 'rac'.

select substr('Oracle',2,3) from dual;



#70. Find the first occurrence of character a from the following string 
'computer maintenance corporation'.

select instr('computer maintenance corporation','a',1,1) from dual;


#71. Replace every occurrence of alphabet A with B in the string Allens (user translate function)

select replace('Allens','A','b') from dual;


#72.Display the information from EMP table. Wherever job ‘manager’ is found it should be displayed
as boss(replace function).

select empi,empname,replace job('Manager','Boss') from emp;
#or
select emp_name, replace (role,'DE','DataEngineer') JOB from emp2;


#73.Display empno, ename, deptno from EMP table. 
Instead of display department numbers display the related department name (use decode function).

select e.empno, e.ename,
d.dname from emp e,dept d where e.deptno = d.deptno;
#or
select c.cid,c.custname,o.oid from customer c,orders o
where o.cid=c.cid;


#74.Display your age in days.
SELECT DATEDIFF(CURDATE(), '2001-05-19') AS Age_in_days;


##75.Display your age in months.

SELECT TIMESTAMPDIFF(MONTH, '1947-08-15', CURDATE()) AS age_in_months;


#76. Display current date as 15th august Friday nineteen forty seven.


