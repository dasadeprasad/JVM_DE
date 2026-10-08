

--------- functions
DELIMITER //
CREATE FUNCTION Adn(a INT, b INT) 
RETURNS INT 
DETERMINISTIC 
BEGIN 
    RETURN a + b; 
END //
DELIMITER ;

select adn(4,7)

#
delimiter //
create function voc(r int, h int)
returns int
deterministic
begin
return 3.142*r*h;
end //
delimiter ;

select voc(3,4)


### select * from employee;
delimiter //
create function annual_sal1(sal int)
returns int 
deterministic
begin
return coalesce(sal) *12 ;
end //
delimiter ;

select annual_sal1(salary) as LPA from Employee;


----------------------------------------------
delimiter //
create function annual_sal12(sal int)
returns int 
deterministic
begin
return ifnull(sal ,0) ;
end //
delimiter ;

select annual_sal12(salary)  from employee;

-------------------------------------------------

delimiter //
create function classify1(sal int)
returns varchar(20) 
deterministic
begin
return case
 when sal > 90000 then 'High'
 when sal > 50000 and sal < 90000 then 'Average' 
 else 'Low' 
 end;
end //
delimiter ;

select classify1(salary) from employee;