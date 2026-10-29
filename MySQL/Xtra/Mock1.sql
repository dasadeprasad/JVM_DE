cust table 
cust_id, custname, age, gender, mobno., email, address,
 
order table
oid, custid, price, pname, pquantity, date

1. find custid and oid and custname

select c.custid, o.oid 
from custname c 
join order o on  c.custid=o.custid;


2. find custid, custname and he/she custorder count

select c.custid, c.custname, count(o.id)as Cust_Count
from cust c
left join 
order o on c.custid=o.custid
group by c.custid,c.custname;

3. find the duplicate cust count 

select custname, email, count(*) as CCount
from cust
group by custname,email
having count(*)>1

