-------- case

select * from salesorder;

select order_id,orderName,amt,
case when amt>=30000 then "Premiun"
when amt>=50000 then "Average"
else "Lowest" end as "Price_Category" from salesorder;


select order_id,orderName,amt,
case orderName 
when 'Mobile' then "samsung"
when 'laptop' then 'hp'
else 'others'  end as "itemsbrand" from  salesorder;
-- where orderName in('Mobile','Laptop');



----------- EXamples -----------------
select *from laptop_data;

select brand,model_year,os,
case 
when 'macOS' then 'Programming'
when 'Windows' then 'Gaming'
else 'OfficeUse' end as 'WorkingStatus' from laptop_data;

SELECT AVG(battery_health_percent), 
case when AVG(battery_health_percent) >70 then 'very good'
when AVG(battery_health_percent) >50 then 'average' 
else 'not that good' end as 'battery analysis'
 FROM  laptop_data group by brand;
 
 -------- aggregated func with 'when' n 'then'

 select sum(case when orderName='Laptop' then amt else 0 end)
 as CompleteData from salesorder;
 
 select avg(case when amt>80000 then amt else 0 end)
  as Premiums from salesorder;
  
select min(case when orderName='mobile' then amt else 0 end)
 as LowPrice from salesorder;
 
 select max(case when OrderName='Mobile' then amt else 0 end)
 as HighPrice from salesorder;
  
 
-----  Multiples ---
select sum(case when ordername='laptop' then  amt else 0
end)as totallaptop,sum(case when orderName='bike' then  amt else 0
end)as totalbike,sum(case when orderName='mobile' then  amt else 0
end)as totalmobile from salesorder;

----- count ---
select count(case when orderName='Mobile' then 1 
end) as MobileCount from salesorder;


  
  
  select * from car_data;
  
  SELECT Brand,Model,Price ,
  case
  when Price>=50000 then 'Premium'
  when Price>=15000 then  'Gold'
  else 'Normal'
  end as Ratings 
  from car_data 
  order by Price asc;
  

  
  ------
SELECT ordername, 
CASE 
WHEN amount > 70000 then 'Premium'
when amount > 50000 then 'gold'
else 'regular' 
end as customer_category FROM salesorder2 order by CASE 
WHEN customer_category = 'Premium' then 1 
WHEN customer_category = 'gold' then 2
else 3 end
;
  

select orderid,ordername,length(ordername) as lengthorder from salesorder 
where length(ordername)>5 ;
select ordername,substring(ordername,1,3)as first3 from salesorder;



------  Transformation - upper / lower / trim 

select * from salesorder;
select order_id,orderName,upper(orderName) as NameUpper from salesorder;
select order_id,orderName,Lower(orderName) as LowerUpper from salesorder;

select trim('  aditya    ')as Cleaned;
select rtrim('    aditya    ')as Cleaned;
select ltrim('  aditya    ')as Cleaned;


