1. Display the dept information from department table.

   select * from dept;    

2. Display the details of all employees.
   
   select * from employee;    
  
3. Display the name and job for all employees.

   select ename,job from emp;

4.Display name and salary for all employees.
    
   select ename,sal from emp;

5.Display employee number and total salary for each employee.
    
   select emp_id, salary+ifnull(null, 0) as total_salary from employee;

6. Display employee name and annual salary for all employees.
   
   select emp_id, concat(first_Name,' ',last_Name) as Name, 12*salary+ifnull(null, 0) as annual_salary 
   from employee;


7.Display the names of all employees who are working in department number 10.

select emp_id, concat(first_Name,' ',last_Name) as Name,department 
from employee 
where department='HR';

8.Display the names of all employees working as clerks and 
drawing a salary more than 3000.

select emp_id, concat(first_Name,' ',last_Name) as Name,job,salary
from employee
where job='clerk' and salary>3000;

9.Display employee number and names for employees who earn commission.

select emp_id,name,commission from employee where commission is not null;

10.Display names of employees who do not earn any commission. 

Select empno, ename
from employee
where commission is null;