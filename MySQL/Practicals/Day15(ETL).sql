---- ETL 
#select * from car_data;

#Extraction
create table c1 as select * from  car_data limit 25; 
select * from c1;

#Transformation
select id,upper(brand) as Brand,model,price from c1;

#dups check
select count(id),brand,price from c1
group by brand,price
having count(id)>1;
