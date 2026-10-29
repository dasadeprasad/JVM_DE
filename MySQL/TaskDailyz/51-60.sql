#51.Display the name of emp who earns highest sal.

select ename from emp;
where sal=(select max(sal) from emp);

#52. Display the employee number and name of employee working as CLERK and earning highest
salary among CLERKS.

select empno, ename
from emp
where job='CLERK' and 
sal=(select max(sal) from emp where job='CLERK');


#53.Display the names of the salesman who earns a salary more than the highest salary of any
clerk.

select ename from emp
where job=='SALESMAN' and sal>(select max(sal) from emp where job='CLERK'); 


#54.Display the names of clerks who earn salary more than that of James of that of sal lesser than
that of Scott.

select ename from emp
where job='CLERK' and sal>(select max(sal from emp where ename='James') and sal<(select max(sal) from emp where ename='Scott');


#55.Display the names of employees who earn a Sal more than that of James or that of salary
greater than that of Scott.

select ename from emp                      
where sal>(select max(sal) from emp where ename='James') or sal>(select max(sal) from emp where ename='Scott');



#56.Display the names of the employees who earn highest salary in their respective departments.

select ename from emp
where sal in (select max(sal) from emp group by deptno);


#57. Display the names of employees who earn highest salaries in their respective job groups.

select ename from emp
where sal in (select max(sal) from emp group by job);


#58. Display the employee names who are working in accountings dept.

select ename from emp
where deptno=(select deptno from dept where ename='ACCOUNTING');



#59.Display the employee names who are working in Chicago.

select empname from emp
where deptno=(select deptno from emp where loc='CHICAGO');


#60. Display the job groups having total salary greater then the maximum salary for managers.

select job,sum(sal)
from emp
where sal > (select max(salary) from emp where job='MANAGER')
 







