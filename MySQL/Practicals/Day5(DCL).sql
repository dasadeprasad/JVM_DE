
 ------------- DCL -----------
#Grant Revoke 

create user 'Jvmuser'@'localhost';
grant select on jvm_mysql.salesorder to 'Jvmuser'@'localhost';
show grants for 'Jvmuser'@'localhost';
revoke select on jvm_mysql.salesorder from'Jvmuser'@'localhost';

grant all on jvm_mysql.salesorder to 'Jvmuser'@'localhost';
-- operations performed
revoke all on jvm_mysql.salesorder from'Jvmuser'@'localhost';
