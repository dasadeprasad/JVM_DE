

CREATE TABLE Empdata 
(EMPID INT, EMPNAME VARCHAR(100), SALARY DECIMAL(10,2), BONUS DECIMAL(10,2), AGE INT, CITY VARCHAR(100));

INSERT INTO EMPDATA(EMPID,EMPNAME,SALARY,BONUS, AGE,CITY) 
values
(101, 'Vikas', 55000.00, 3000.00, 23, 'Banglore'),
(102, 'Priya', 67000.00, 6000.00, 28, 'Mumbai'),
(103, 'Aditya', 98000.00, 8000.00, 25, NULL),
(104, 'Raj', 20000.00, 5000.00, 26, 'Delhi'),
(105, 'Sam', 65000.00, NULL, 28, 'Pune');

INSERT INTO EMPDATA
values
(106, 'Dan', 36000,NULL, 29, 'Hyderabad');

ALTER TABLE EMPDATA 
MODIFY COLUMN EMPID INT NOT NULL AUTO_INCREMENT,
ADD PRIMARY KEY (EMPID);

select * from empdata;

select empname,salary+bonus as TotalSalary 
from empdata;


---------------------- coalesce() for NULL values
--- Null Handling

select coalesce(null,10);

select salary+coalesce(bonus,0) as totalSal
from empdata;

-- for string
select coalesce(NULL,NULL,'Mumbai');

select empname,coalesce(city,'City_Unavailable') as city
from empdata;

--
select * from empdata where city is NULL;

#Q - wihtout bonus
select *from empdata where Bonus is NULL;

#Q - with bonus
select * from empdata where bonus  is NOT NULL;


--- handling duplicate data

select empid,empname,count(*) as total 
from empdata
group by empid,empname having count(*)>1;

select distinct(empid),empname 
from empdata;

select empid,empname,upper(city)
from empdata 
where city is not null;

select empid,empname,
(coalesce(upper(city),'City Not Found')) as city 
from empdata 
where city is not null;

------ 
SET SQL_SAFE_UPDATES = 0;

update empdata
set age=-26
where empid=104;


select empid,empname,
case when
age<0 then 'Invalid'/Null
else age END as CleanedData
from empdata;


select empname, salary, 
case when salary is NULL then 'NOT_LISTED' 
WHEN salary > 75000 THEN 'LEV-1' 
WHEN SALARY > 25000 AND SALARY < 50000 THEN 'LEV-3' 
WHEN SALARY > 50000 AND SALARY < 70000 THEN 'LEV-4' 
ELSE 'LEV-5' 
END AS SALARY_EVALUATION 
FROM EMPDATA;


