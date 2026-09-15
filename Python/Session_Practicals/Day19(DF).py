#Day 19

import pandas as pd  

df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")
#print entire dataset
#print(df) 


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
print(df.info())    

#describe (count min max )
print(df.describe())

#prints only numeric values
print(df.describe(include="all"))


#prints datatypes
print(df.dtypes)



#Handling missing values

import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#returns true for missing data
print(df.isna()) 

#prints the count of  missing data
print(df.isna().sum())


#rows containing missing data
print(df.isnull().any(axis=1))


print(df[df["device_id"].isnull()])

#Removing

import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#drop missin data rows and remove col as well 
df1=df.dropna(axis=1)

print(df1)
print(df.isna().sum())




# Data Filling


import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#fill unknown into string colu  mn
df["usage_type"]=df["usage_type"].fillna("Unknown")
print(df["usage_type"].head())

df2=df["charging_cycles"]=df["charging_cycles"].fillna(df["charging_cycles"].mean)
print(df2.head())


#fill previous data into forward
df2=df["model_year"]=df["model_year"].ffill()
print(df2.head(6))

#fill forward data into forward
df2=df["model_year"]=df["model_year"].bfill()
print(df2.head(6))



#Remove Duplicates

import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#returns true if duplicate data
print(df.duplicated().head(10))

print("Sum: ",df.duplicated().sum()) #count

df=df.drop_duplicates()
print(df.sum())




#upper lower replace

import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")      

print(df)

df.columns=df.columns.str.upper() #convers col into upper
print(df.head())

df.columns=df.columns.str.lower() #convers col into lower
print(df.head())

df.columns=df.columns.str.replace(" ","_") 
print(df.head())

df=df.rename(columns={"os":"Operating-system"})
print(df.head())



#handling negative values/data

print(df["daily_usage_hours"]<0)
print(df)

df.loc([df["daily_usage_hours"]<0,"daily_usage_hours"])


#Data validation

import pandas as pd  
df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")      

print("Min Hours:",df["daily_usage_hours"].min())
assert df["daily_usage_hours"].min()>3
print(df.head(10))

# assert df["device_id"].is_unique


