
import sqlite3
import pandas as pd
conn=sqlite3.connect("test.db")
df=pd.read_sql_query("select * from table_csv",conn)
print(df)