--------------- Change Data Capture --- CDC----------------

select *from car;
alter table car add column updatedat timestamp default current_timestamp on update 
current_timestamp;
 SET SQL_SAFE_UPDATES = 0;
update car set price=60999 where id=50;

select * from car;


update car set price=99910 where id=4;

-------- Binary 
show binary logs;


----------- Hard and soft delete
select *from car;
alter table car 
add column isdelete int not null  default 0;
update car set isdelete=1 where id=50;
select *from car;

---------------- scd 
select *from car;

create table car0 as select id,brand,price,color as OG_Color 
from car;
update car0 set OG_color='Gray' where id=50;
select * from car0;


select c1.id,c1.brand,c1.COLOR AS OLD_COLOR, 
c2.OG_Color AS NEW_COLOR 
FROM car c1
INNER JOIN car0 as c2 ON c1.ID=c2.ID;


#ALTER TABLE car ADD PRIMARY KEY (ID);

CREATE TABLE car_history (
    ID int,
    history_id int PRIMARY KEY,
    brand VARCHAR(100),
    Price int,
    changed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_car FOREIGN KEY (ID) 
	REFERENCES car(ID)
);
desc car_history;
select * from car_history;


---------
CREATE TABLE SCD3 (previous_color varchar(100), current_color varchar(100), id int);



DELIMITER //

CREATE TRIGGER scd3
BEFORE UPDATE ON car
FOR EACH ROW
BEGIN
    IF NEW.color <> OLD.color THEN
        INSERT INTO scd3
        VALUES (OLD.color, NEW.color, OLD.id);
    END IF;
END //

DELIMITER ;


UPDATE car set color = 'orange' where id =2;

select * from SCD3;

