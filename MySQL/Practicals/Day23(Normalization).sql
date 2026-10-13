----- normalization

create table cardetails (ORDERID  INT, CNAME VARCHAR(100),CBRAND VARCHAR(100));

INSERT INTO cardetails (ORDERID, CNAME, CBRAND) VALUES
(1, 'Raj', 'Honda'),
(2, 'Sam', 'Toyota'),
(3,'Ram','Tata');

select * from cardetails;

#1NF
create table cardetails1f (ORDERID  INT primary key, CNAME VARCHAR(100),CBRAND VARCHAR(100);
INSERT INTO cardetails1f VALUES(1,'Raju','Hyundai'),
(1,'Raju','mahindra'),(2,'Shyam','Tata'),(2,'Shyam','audi');
)
select * from cardetails1f;

#2 NF

create table orderdetails(orderid int primary key , cname varchar(50) not null);
insert into orderdetails values(1,'Prasad'),(2,'Aditya'),(3,'Ram');
select * from orderdetails;

create table branddet(orderid int not null ,brand varchar(50) not null ,
primary key (orderid,brand),
foreign key(orderid) references orderdetails(orderid));

insert into branddet values(2,'Tata'),(2,'Mahindra'),(1,'BMW');
select * from branddet;


#3NF
create table branddetails3nf (BRANDID  INT primary KEY, BRANDNAME VARCHAR(100),COUNTRY VARCHAR(100));
INSERT INTO branddetails3nf VALUES(1,'Hyundai','Korea'),
(2,'mahindra','India');
select * from branddetails3nf;

create table cardetails3nf (CARID  INT primary key, BRANDID INT, FOREIGN KEY (BRANDID)
        REFERENCES branddetails3nf(BRANDID));
INSERT INTO cardetails3nf VALUES(101,1),(102,2);
select * from cardetails3nf;


#BC-NF

create table salesrep (salerep INT PRIMARY KEY, brand varchar(100));
desc salesrep;
insert into salesrep values(101,'TATA'),(102,'Mahindra'),(103,'BMW');
select * from salesrep;

create table carsales (carid INT PRIMARY KEY, salerep INT, FOREIGN KEY (salerep) references salesrep(salerep));
desc carsales;
insert into carsales values(4,102);
select * from carsales;



