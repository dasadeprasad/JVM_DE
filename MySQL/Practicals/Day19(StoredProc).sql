------ Stored Procedure

#define
delimiter //
create procedure selectdata1(in empid int)
begin
select *from emp where empid=empid;
end 
delimiter ;
#call
call selectdata1(5);


#2
delimiter //
create procedure selectdata11(in Empid int,in empname varchar(90))
begin
select * from empdata where Empid=empid and empname=EmpName;
 end //
delimiter ;

call selectdata11(2,'raj');

#multiple in
select * from employee;

delimiter //
create procedure SP1(in id int , in department varchar(50))
begin
select *from employee where id=id and department=department;
 end //
delimiter ;

call SP1(1,'IT')

#Insert
delimiter //
create procedure selectdata8(in emp_id int, in pan_no int,in name1 varchar(20))
begin
insert into jvmemp values(emp_id,pan_no,name1);
 end //
delimiter ;
call selectdata8(4,104,'Jay');
select * from jvmemp;


#update
DELIMITER //
CREATE PROCEDURE car(
    IN p_car_year INT,
    IN p_car_brand VARCHAR(100)
)
BEGIN
    SELECT *
    FROM car_data
    WHERE Year = p_car_year
      AND brand = p_car_brand;
END //
DELIMITER ;
call car(2004,'Jeep');

###### out parameter

delimiter //
create procedure SP2(out totalrows int)
begin
select count(*) into totalrows from car_data;
end //
delimiter ;

call SP2(@total);
select @total;


####inout
delimiter //
create procedure updatenum(inout num int)
begin
set num=num+5;
end //
delimiter ;
set @number1=10;
call updatenum(@number1);
select @number1;


#
delimiter //
create procedure aoc (in rad int)
begin
select 3.14 *rad*rad as AreaofCircle;
end //
delimiter ;

call aoc(3);


#ex InOut
#VOC
delimiter //
create procedure SP3(in r int,in h int,out res decimal(5,2))
begin
select 3.142*r*h as Volume;
end //
delimiter ;

call SP3(5,8,@res);

#Rect
delimiter //
create procedure SP4(in l int,in b int,in h int,out res decimal(5,2))
begin
select l*b*h as Area;
end //
delimiter ;

call SP4(8,7,12,@result);

#CaseStudy
select * from employee;

delimiter //
create procedure update_sal (in empid int,in NewSal int )
begin
update employee
set salary=NewSal
where emp_id=empid;
commit;
end//
 delimiter ;

call update_Sal(1,78000);
select *from employee;


