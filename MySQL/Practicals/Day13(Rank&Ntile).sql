
select *from emp3;

 ---- rank / dense rank/ percent rank
 
select emp_id,row_number() over (order by emp_id) as "rownumber",
rank() over (order by emp_id) as"rank",
dense_rank() over (order by emp_id) as"dense_rank",
percent_rank() over (order by emp_id) as "percent_rank" from emp3;


----- first value / last value /lead / lag

select emp_id,first_value(emp_id) over (order by emp_id) as "first_value",
last_value(emp_id) over (order by emp_id) as"last_value",
lead(emp_id) over (order by emp_id) as"lead",
lag(emp_id) over (order by emp_id) as "lag" from emp3;


-------- ntile ;

select emp_id,emp_name,ntile(5) over (order by emp_id) as "GrpNo"from emp3;


###
select * from car_data limit 10;


SELECT 
    ID,
    Brand,
    Model,
    Price, 
    ROW_NUMBER() OVER (ORDER BY Price DESC) AS PriceRank, 
    RANK() OVER (ORDER BY Price DESC) AS NewPriceRank, 
    NTILE(50) OVER (ORDER BY Price DESC) AS GroupT 
FROM 
    car_data;