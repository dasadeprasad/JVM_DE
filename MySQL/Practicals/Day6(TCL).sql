----------- Commit & rollback

select *From salesorder;
set SQL_safe_updates=0;
 
start transaction;
update salesorder set amt=amt-500;
commit;

start transaction;
update salesorder set amt=amt-500;
select *From salesorder;
rollback;


----------- Rollback

 start transaction;
update salesorder set amt=amt-500;
savepoint point1;
update salesorder set amt=amt+1500;
SELECT * FROM salesorder;
rollback to savepoint point1;


commit;