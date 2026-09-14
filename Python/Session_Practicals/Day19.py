#Day 19


import pandas as pd  

df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")
#print entire dataset
#print(df) 

"""
#print first 5 rows
print(df.head(5))  

#print last 1 row
print("\nTail--->",df.tail(1))

#print random
print(df.sample(5))

# ROWS: COLS
print("Shape:::::",df.shape())


#print all columns
print(df.columns())

#Information


#information
print(df.info())

#describe (count min max )
print(df.describe())

#prints only numeric values
print(df.describe(include="all"))
"""

#prints datatypes
print(df.dtypes)













