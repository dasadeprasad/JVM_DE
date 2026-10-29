#41
Display name, Sal, hra, pf, da, total Sal for each employee.
The output should be in the order of total Sal,
hra 15% of Sal, da 10% of sal,
pf 5% of sal total salary will be (sal*hra*da)-pf.


select ename, sal, (sal*0.15) as hra, (sal*0.10) as da, (sal*0.05) as pf, (sal+(sal*0.15)+(sal*0.10)-(sal*0.05)) as total_sal
from emp
order by total_sal asc;

#42.Display dept numbers and total number of employees within each group.

select deptno, count(*) as total_employees
from emp
group by deptno;


#43.Display the various jobs and total number of employees with each job group.

select job,count(*) as Total_Emps
from emp
group by job;


#44.Display department numbers and total salary for each department.

select deptno,sum(sal) as tot_salary
from emp
group by deptno;


#45.Display department numbers and maximum salary for each department.

select deptno,max(sal) as max_sal
from emp
group by deptno;


#46.Display the various jobs and total salary for each job.

select job,sum(sal) as tot_salary
from emp  
group by job;


#47.Display each job along with minimum sal being paid in each job group.

select job,min(sal) as min_sal
from emp
group by job;


#48.Display the department numbers with more than three employees in each dept.

select deptno,count(*) as empNo
from  emp
group by deptno
having count(*)>3;


#49.Display the various jobs along with total sal for each of the jobs where total sal is greater than
40000.

select job,sum(sal) as tot_salary
from emp
group by job
having tot_salary>40000;


#50.Display the various jobs along with total number of employees in each job. 
The output should contain only those jobs with more than three employees.

select job,count(*) as total_emp
from emp
group by job
having count(*)>3;