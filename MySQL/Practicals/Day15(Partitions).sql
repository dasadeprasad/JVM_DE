

create TABLE JVMOrders (
    orderid INT,
    orderdate DATE,
    amount DECIMAL(10,2)
) 
PARTITION BY RANGE (YEAR(orderdate)) (
    PARTITION adi2023 VALUES LESS THAN (2023),
    PARTITION adi2025 VALUES LESS THAN (2025),
    PARTITION adi2027 VALUES LESS THAN (2027),
    PARTITION adi_future VALUES LESS THAN MAXVALUE
);


select *from information_schema.partitions 
where table_name='JVMOrders';


insert into JVMOrders values(101,now(),25000.87);
insert into JVMOrders values(102,'2025-10-10',25000.87);

select * from JVMorders;
SET SQL_SAFE_UPDATES = 0;

select partition_name,table_rows from information_schema.partitions 
where table_name='JVMOrders';


#cardata

alter table car_data partition by range(year)
(
PARTITION adi1990 VALUES LESS THAN (1991),
PARTITION adi1995 VALUES LESS THAN (1996),
PARTITION adi2000 VALUES LESS THAN (2022),
PARTITION adimax VALUES LESS THAN maxvalue
);

select *from information_schema.partitions 
where table_name='car_data';

select * from car_data partition(adi2000) limit 5;


#

create table cust123
(cid int,cname varchar(90),city varchar(90),country varchar(20))
partition by list  columns (country)
(
partition p_india values in ('india'),
select *from information_schema.partitions 
where table_name='cust123';

partition p_usa values in ('usa'),
partition p_others values in('canada','japan')
);

