------------------- Day 5 ---------------------

---------- Distinct

       --  select * from salesorder;
-- update salesorder set amt=99000 where order_id=1;       
-- insert into salesorder values (5,'mobile',75000)
-- update salesorder set orderName='PS5 Pro' where order_id=1;
-- select distinct ordername from salesorder;
-- update salesorder set amt =60000 where order_id = 5;
-- select distinct ordername,amt from salesorder;


------------ Filter 
select * from salesorder where amt >= 50000;
select * from salesorder where amt >=25000 and amt<=50000;
select * from salesorder where amt >=25000 or amt<=50000;
select * from salesorder where NOT order_id=5;
select * from salesorder;


------------------ IN / NOT IN
select * from salesorder where orderName in ('mobile','laptop','mobile');
select * from salesorder where orderName not in ('mobile','laptop','mobile');

-------------- RANGE / Between
select * from salesorder where amt between 50000 and 80000;
 
 --------- Like 
select *from salesorder where orderName LIKE 'PS%';#FILTER USING LIKE HERE %MEANS NO.OF CHARECTERS
select *from salesorder where orderName LIKE '_A%';#FILTER USING LIKE HERE _MEANS SINGLE CHARECTER
select *from salesorder where orderName LIKE '%P';#FILTER USING LIKE WHERE U KNOW ONLY LAST CHARECTER
select *from salesorder where orderName LIKE '%T%';#FILTER USING LIKE WHERE U KNOW ONLY MIDDLE CHARECTER;
 
 
---------- Sorting

#Ascending / #Descending
select * from salesorder order by amt asc; 
select * from salesorder order by amt desc; 

#sorting using ascending using multiple column
select *from salesorder order by amt asc ,order_id desc;

------- LIMIT  
 select *from salesorder limit 2;
 select *from salesorder limit 3,2;
 
 
 commit;

