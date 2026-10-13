--- SUB-Queries

select *From employee;

#find the employee whose salary is greater than the average salary of all employees
select *from employee where salary >(select avg(salary)from employee);

#find the name only of employee who is earning more than the min salary
select first_name from employee where salary>(select min(salary) from employee);

#1--Scalar Sub-query

select * from employee where department in('IT','HR') and
 (select salary where hire_date>'2023-06-19');

# find the records with salary less that record with emp_id 101
select first_name,salary from employee where salary > (select min(salary) from employee where emp_id=1);

-------
create table car as (select * from car_data limit 5);
select * from car;

#2.single Row subQuery

#Find name of brand whos price is equal to highest price
select brand from car where price=(select max(price) from car);

#find name,brand  who have same year as id 2
select id,Brand,Year from car where Year=(select Year from car where id=50);

select * from car_data;
#3.multiple row subQuery
#find car whos whhose yar matches  year of any LanRover

#In

select id,brand ,Year from car_data
where year in
(select Year from car_data where brand='Land Rover');

select id,brand,Color,price from car_data
where Color =
(select * from car_data where Color='Silver');


#Any
select max(price) from car_data where Brand='Land Rover';

#find cars whos  price is greater than price of any Land Rover
select id,brand ,price from car_data
where price > any
(select Price from car_data where brand='Land Rover');


#All
#find cars whos  price is greater than price of all Land Rover's
select id,brand ,price from car_data
where price > all
(select Price from car_data where brand='Land Rover');


#Not in
select id,brand ,Year from car_data
where Year NOT IN
(select Year from car_data where brand='Land Rover');

#Exists
#find cars whose year mtaches the year of at least one land rover

select c.id,c.brand ,c.year from car_data c where exists
(select 1 from car_data lr where lr.brand='land rover'
and lr.year=c.year)

