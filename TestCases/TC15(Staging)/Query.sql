-- Create Database

CREATE DATABASE staging_db;
CREATE DATABASE production_db;


-- Create source table
USE staging_db;
CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    city VARCHAR(50),
    updated_at TIMESTAMP
    DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP
);

INSERT INTO customers
(customer_id, customer_name, city)
VALUES
(1, 'Aditya', 'Pune'),
(2, 'Rahul', 'Mumbai'),
(3, 'Amit', 'Solapur'),
(4, 'Sneha', 'Hyderabad');

select * from customers;

-- Create target table
USE producation_db;

CREATE TABLE customers (
    customer_id INT PRIMARY KEY AUTO_INCREMENT,
    customer_name VARCHAR(100),
    city VARCHAR(50),
    updated_at TIMESTAMP
    DEFAULT CURRENT_TIMESTAMP
    ON UPDATE CURRENT_TIMESTAMP
);


-- Create watermark table

CREATE table production_db.watermark(
 process_name VARCHAR(50) PRIMARY KEY,
 last_sync_time DATETIME
 );
 
 
 -- Initialize watermark
INSERT INTO production_db.watermark
 VALUES ('customer_sync', '1970-01-01 00:00:00');
 
 select * from watermark;
 
 ---  Create stored procedure ----------------------------
#1 Read the previous watermark.
#2 Extract new or updated records.
#3 Insert or update target records.
#4 Update the watermark after successful synchronization.


DELIMITER //

CREATE procedure production_db.sync_customers()
BEGIN
	DECLARE v_last_sync DATETIME;
	DECLARE v_new_watermark DATETIME;

START transaction; 

-- get precious watermark 
    SELECT last_sync_time
     INTO v_last_sync
     FROM production_db.watermark
     WHERE process_name = 'customer_sync'
     FOR UPDATE;
    
-- Get latest source timestamp
	 SELECT COALESCE(MAX(updated_at),v_last_sync)
	  INTO v_new_watermark
	 FROM staging_db.customers;
     
-- Insert new records and update existing records
	 INSERT INTO production_db.customers
     (customer_id, customer_name, city, updated_at)
      
	   SELECT customer_id, customer_name, city, updated_at
       FROM staging_db.customers
       WHERE updated_at > v_last_sync
	   AND updated_at <= v_new_watermark
     
       ON duplicate key update
		customer_name=VALUES(customer_name),
        city=VALUES(city),
        updated_at = VALUES(updated_at);
        
-- Update Watermark
	 UPDATE production_db.watermark
	 SET last_sync_time=v_new_watermark
	 WHERE process_name='customer_sync';
      
	 COMMIT;
     
END //
DELIMITER ;     

-- Procedure call
CALL production_db.sync_customers();


-- Check synchronized records:
SELECT * FROM production_db.customers;

-- Check watermark:
SELECT * FROM production_db.watermark;

-- Check incremental Loading 
INSERT INTO staging_db.customers
(customer_name, city)
VALUES
('Priya', 'Bangalore');

#
select *from staging_db.customers;
select *from production_db.customers;
#

-- check by updating data
UPDATE staging_db.customers
SET city = 'Delhi'
WHERE customer_id = 2; -- city changed to delhi


-- Procedure call
CALL production_db.sync_customers();

-- Verify
select *from production_db.customers; --- Updated in prod



######## Schedule the stored procedure automatically
-- Use MySQL Event Scheduler.
SET GLOBAL event_scheduler = ON;

Show events; -- NA

-- Create an event:
CREATE EVENT hourly_customer_sync
ON SCHEDULE EVERY 1 HOUR
DO
CALL production_db.sync_customers();

#or

CREATE EVENT update_prod_event
ON SCHEDULE EVERY 10 MINUTE
DO
  CALL production_db.sync_customers(); 



---------------------- trying and verifying by inserting data

INSERT INTO staging_db.customers
(customer_name, city)
VALUES
('Sanjay', 'Chennai'),
('Neha', 'Delhi'),
('Kiran', 'Hyderabad');

-- Hourly proc will run automatically and we can verify

