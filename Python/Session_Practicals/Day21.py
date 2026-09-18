#Day21

#Python with SQL
#MySQL

"""

import sqlite3
conn=sqlite3.connect('test.db')
print("DB created successfully!")

#cursor
cur=conn.cursor() 

"""
#cur.execute("""  create table Student(id number,name text,city text) """)
#cur.execute(""" insert into Student(id,name,city) values(2,"Prasad","sol") """)
#cur.execute(""" select name from Student  """)
"""

row=cur.fetchall()
print(row)

conn.commit()
conn.close()

"""

#Data fetch
#MAX MIN MEAN 
 
"""

import sqlite3
with sqlite3.connect('test.db') as conn:

#conn=sqlite3.connect('test.db')
 
 print("---Database Entered---")

 cur=conn.cursor()
#cur.execute( create table IF NOT EXIST t1 (id int,name text,sal int) )
 print("Table Created")
#cur.execute( insert into t1(id,name,sal) values(102,"Sam",15000) )
#print("Data Filled")

 cur.execute( ' select * from t1 ')
 print("Data fetchingg: ")
 row=cur.fetchall()
 for i in row:
    print(i)

 cur.execute( SELECT AVG(sal), MAX(sal), MIN(sal) FROM t1 )
 sal_mean,sal_max,sal_min = cur.fetchone()
 print("MAX:",  sal_max)
 print("MIN:", sal_min)
 print("MEAN", sal_mean)


"""



"""
#Pandas to SQL

import sqlite3
import pandas as pd
conn=sqlite3.connect("test.db")

# Converting into DF
df=pd.read_sql_query("SELECT * FROM t1 WHERE SAL<10000", conn)

print(df)

"""

#Pandas to SQL

import sqlite3
import pandas as pd

conn=sqlite3.connect("test.db")
df=pd.read_sql_query('select * from Emp',conn)
print(df)

conn.close()



#SQL ---- Pandas
   
import sqlite3
import pandas as pd

data={
    "Name":["Aditya","Raj","Sam"],
    "age": [24,25,26],
    "salary":[25000,45000,65000]
     }

df=pd.DataFrame(data)
print(df)   

conn=sqlite3.connect("test.db")
df.to_sql("Emp",conn)

conn.commit()
conn.close()


#CSV

import pandas as pd 
import sqlite3
with sqlite3 .connect("test.db") as conn:

#Extraction

 df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\my_file.csv")
print(df.head(5))

#Transformation
df=df.dropna() #remove dups
df=df[(df['Shows']>=50) & (df["Shows"]<=60)]
print("Data has cleaned")

#loading
df.to_sql('table_csv',conn)
#conn.close()
print("Data has been loaded")

df=pd.read_sql_query('Select * from table_csv',conn)
print(df.head())

#Loaded Table fetching 
 
import sqlite3
import pandas as pd
conn=sqlite3.connect("test.db")
df=pd.read_sql_query("select * from table_csv",conn)
print(df)


