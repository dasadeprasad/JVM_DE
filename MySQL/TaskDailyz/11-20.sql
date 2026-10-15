--------------------11-20

11. Display the names of employees who are working as clerk, salesman or analyst and
drawing a salary more than 3000.

select name from emp
where job in ('clerk','salesman','analyst') and sal>3000;


12. Display the names of employees who are working in the company for the past 5 years.

select name from emp where sysdate-hiredate>5*365;


13. Display the list of employees who have joined the company before 30th June 90 or after 31st
dec 90.

select * from emp where hiredate between '30-jun-1990' and '31-dec1990';


14. Display current date.
select sysdate from dual;

15. Display the list of users in your database (using log table).
select * from dba_users;

16. Display the names of all tables from the current user.
select * from tab;

17. Display the name of the current user.
show user;

18. Display the names of employees working in department number 10 or 20 or 40 or employees
working as clerks, salesman or analyst.

select enames from emp where dept in(10,20,30) 
or job in ('clerk','salesman','analyst');


19. Display the names of employees whose name starts with alphabet S.

select ename from emp 
where ename like 'S%';


20. Display employee names for employees whose name ends with alphabet.

select ename from emp
where ename like'%S';



