
21. Display the names of employees whose names have second alphabet A in their names.  

select ename from emp
where ename like'_A%';

22. Display the names of employees whose name is exactly five characters in length.  

select ename from emp
where length(ename)=5;

23. Display the names of employees who are not working as managers.  
select ename from emp
where job <>'manager';

or

select * from emp minus (select * from emp where empno in (select mgr from emp));


24. Display the names of employees who are not working as SALESMAN or CLERK or ANALYST.  

select ename from emp
where job ni in('SALESMAN','CLERK','ANALYST');


25.Display all rows from EMP table.  The system should wait after every screen full of information.

set pause on; 


26. Display the total number of employees working in the company.  

select count(*) from emp;


27. Display the total salary being paid to all employees.  

select sum(sal) from emp;
or
select sum(sal)+sum(nvl(comm,0)) from emp;  

28. Display the maximum salary from emp table.
  select max(sal) from emp;  

29.Display the maximum salary from emp table. 
 select max(sal) from emp;    

30. Display the average salary from emp table. 
 select avg(sal) from emp;   



