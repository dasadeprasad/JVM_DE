31. Display the maximum salary being paid to CLERK.  

selectmax(sal) from emp
 where job='CLERK';

32. Display the maximum salary being paid in dept no 20.  

 select max(sal) from emp
 where depto=20;


33. Display the min Sal being paid to any SALESMAN. 

 select min(sal) from emp where job='SALESMAN';  

34. Display the average salary drawn by managers. 

 select avg(sal) from emp where job='MANAGER';  

35.Display the total salary drawn by analyst working in dept no 40.  
 
 select sum(sal) from emp where job='ANALYST' and deptno=40;

36. Display the names of employees in order of salary i.e.
the name of the employee earning lowest salary should appear first.

 select ename from emp order by sal asc;

37. Display the names of employees in descending order of salary.  

 select ename from emp order by sal desc;

38.Display the details from emp table in order of emp name.  

 select * from emp order by ename asc;

39. Display empno, ename, deptno, and sal.Sort the output first 
based on name and within name by deptno and within deptno by Sal; 

 select empno,ename,deptno,sal from emp
 order by ename asc,
 deptno asc,
 sal asc;

40. Display the name of the employee along with their annual salary (Sal * 12).
   The name of the employee earning highest annual salary should appear first

    select ename,sal*12 as Annual_salary
    from emp
    order by Annual_salary desc;




