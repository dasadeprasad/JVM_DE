-- -- Time Dimension Table

create table dim_time(
    time_id int  AUTO_INCREMENT primary key,
    full_date DATE NOT NULL UNIQUE,
    day_of_week varchar(15),
    month INT,
    quarter INT,
    year INT
);

-- -- 2. Region Dimension Table

create table dim_reg(
region_id int PRIMARY KEY,
region_name VARCHAR(50) NOT NULL,
country VARCHAR(50) NOT NULL,
State VARCHAR(50),
city VARCHAR(50)
);


-- -- 3. Product Dimension Table (Designed for SCD Type 2)

CREATE TABLE Products(
product_sk int auto_increment primary key,  -- surrogate key
product_id  VARCHAR(20) NOT NULL,   -- Natural key
product_name VARCHAR(100) NOT NULL,
category VARCHAR(50),
unit_price DECIMAL(10,2) NOT NULL,
effective_Date DATE NOT NULL,
end_date DATE Default '9999-12-31',
is_current boolean default TRUE
);

-- -- 4. Sales Fact Table

CREATE TABLE Fact_Sales(
Sales_id int auto_increment primary key,
time_id int  NOT NULL,
region_id int NOT NULL,
product_sk int NOT NULL,
quantity_sold int NOT NULL,
total_amount DECIMAL(10,2) NOT NULL,
foreign key(time_id) references dim_time(time_id),
foreign key(region_id) references dim_reg(region_id),
foreign key(product_sk) references Product(product_sk)
);

desc products;


-- Load Time Dimension
INSERT INTO dim_time (full_date, day_of_week, month, quarter, year) VALUES
('2026-11-20', 'Friday', 11, 4, 2026),
('2026-11-21', 'Saturday', 11, 4, 2026);

SELECT * FROM dim_time;

-- Load Region Dimension
INSERT INTO dim_reg (region_id,region_name, country, state, city) VALUES
(1,'West', 'India', 'Maharashtra', 'Pune'),
(2,'South', 'India', 'Karnataka', 'Bengaluru');


SELECT * FROM dim_reg;


-- Load Product Dimension (Initial Version)
INSERT INTO products (product_id, product_name, category, unit_price, effective_date, end_date, is_current) VALUES
('101', 'Wireless Mouse', 'Electronics', 1200.00, '2026-01-01', '9999-12-31', TRUE),
('102', 'Mechanical Keyboard', 'Electronics', 4500.00, '2026-01-01', '9999-12-31', TRUE);

SELECT * FROM products;

-- Load Sales Fact Table
INSERT INTO fact_sales (time_id, region_id, product_sk, quantity_sold, total_amount) VALUES
(1, 1, 1, 5, 6000.00),   -- 5 Wireless Mice in Pune on 2026-11-20
(2, 2, 2, 2, 9000.00);   -- 2 Mechanical Keyboards in Bengaluru on 2026-11-21

INSERT into fact_sales (time_id, region_id, product_sk, quantity_sold, total_amount)
VALUES (2, 1, 3, 3, 12000.00);

select * from fact_sales;


-- Step 1: Expire the current active record for 101
START TRANSACTION;

UPDATE products
SET end_date='2026-11-23',
is_current=FALSE
WHERE product_id=101
AND is_current=TRUE;

SET SQL_SAFE_UPDATES = 0;

-- Step 2: Insert the new version of 101 with the updated price.

INSERT INTO products (product_id, product_name, category, unit_price, effective_date, end_date, is_current)
VALUES (103, 'Headset', 'Electronics', 2500.00, '2026-11-24', '9999-12-31', TRUE),
	   (104, 'Speakers', 'Electronics', 3500.00, '2026-11-24', '9999-12-31', TRUE),
	   (105, 'Computer Table', 'Set Up', 15000.00, '2026-11-24', '9999-12-31', TRUE);

COMMIT;


describe products;

update products
set product_id=101
where product_sk=3;

select * from products;

select * from fact_sales;






