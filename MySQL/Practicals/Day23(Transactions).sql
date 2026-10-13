
select *from car;
set sql_safe_updates=0;
START TRANSACTION;

UPDATE CAR SET PRICE = 60000 WHERE ID = 50;
SELECT * FROM CAR WHERE ID = 50;

SAVEPOINT s1;

UPDATE CAR SET PRICE = 62000 WHERE ID = 50;
SELECT * FROM CAR WHERE ID = 50;

SAVEPOINT s2;

UPDATE CAR SET PRICE = 64000 WHERE ID = 50;
SELECT * FROM CAR WHERE ID = 50;

SAVEPOINT s3;

-- 2. THIS WILL NOW WORK SUCCESSFULLY
ROLLBACK TO s1;

-- 3. VERIFY: The price will show 60000 again
SELECT * FROM CAR WHERE ID = 50;

-- 4. COMMIT OR ROLLBACK THE REST OF THE TRANSACTION
COMMIT; 

------------------ Events
show variables like 'event_scheduler';
show events;
# set on off;
set global event_Scheduler=ON;
set global event_Scheduler=OFF;

create table car_e (logid int, carid int, car_price int, check_date datetime);

create event Event1 on schedule every 1 minute
starts current_timestamp() +interval 1 minute
do
insert into car_e values(101,1,45000,now());
select * from car_e;

#to stop Event
alter event Event1 disable;