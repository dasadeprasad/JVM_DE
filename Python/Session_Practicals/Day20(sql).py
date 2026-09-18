#Query

"""
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

print(df.query("daily_usage_hours>8 and os=='windows'"))

print(df.query("battery_health_percent>80 and charging_cycles >350"))


#Sorting

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

print(df.sort_values(by="battery_health_percent", ascending=False).head())

#sorting with multiple columns
print(df.sort_values(by=["brand","battery_health_percent"],ascending=[False,True]).head())

"""

# Renaming
# inplace=true --change the  same dataset where you are working

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

print("OG",df.head(2))

df.rename(columns={"daily_usage_hours":"daily_hours","model_year":"model"},inplace=True)
print("<< Renamed >>>>>\n",df.head(2))

df.rename(columns={"device_id":"id_device"},inplace=True)
print("<< Renamed >>>>>\n",df.head(2))


# Replace

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#reading dataset

df2=df.replace({"Yes":"Problem",  "No":"Normal"}).head(10)
print(df2["overheating_issues"])




#Apply
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

def bh(health):
    if health>=90:
        return "Excellent"
    else:
        return "Poor"

df2=df.copy()
df2["bh"]=df2["battery_health_percent"].apply(bh)
print(df2[["device_id","battery_health_percent","bh"]].head())    



#Using Lambda
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

def bh(health):
    if health>=90:
        return "Excellent"
    else:
        return "Poor"

df2=df.copy()
df2["daily_usage"]=df2["daily_usage_hours"].apply(lambda x:x*60)

print(df2[["device_id", "daily_usage_hours","daily_usage"]].head())    



# laptop of each brand

print(df.groupby("brand")["device_id"].count())
#Mapping Data
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#rating Data set 
Rating={
        1:"Very Poor",
        2:"Poor",
        3:"avg" ,
        4:"good" ,
        5:"Very good"
       }

df2=df.copy()
df2["Performance"]=df2["performance_rating"].map(Rating)
print(df2[["device_id","Performance"]].head())



#Data Aggregation
#Groupby

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#print the count of laptop of each brand

print(df.groupby("brand")["device_id"].count())

print("Mean: \n",df.groupby("brand")["battery_health_percent"].mean())
print(df.groupby("brand")["battery_health_percent"].sum())

print(df.groupby("brand")["daily_usage_hours"].max())



#multiple Aggregation
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

res=df.groupby("brand")[["battery_health_percent","daily_usage_hours","charging_cycles"]].mean()
print(">>> \n",res)


#agg()
import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

res=df.groupby("brand")["battery_health_percent"].agg(["min","max","mean"])

print(res)


#groupby with 2 or more cols

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

res=df.groupby(["brand","os","usage_type"])["battery_health_percent"].mean()
print("====>> ",res)

#count
print("Count==>>",df.groupby(["brand","os","usage_type"])["battery_health_percent"].count())



#Merging

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

p1=df[["device_id","brand"]].copy()
p2=df[["device_id","battery_age_months"]].copy()

p1index=p1.set_index("device_id")
p2index=p2.set_index("device_id")


#common in both dataset
res=p1index.join(p2index,how='inner')
print("Common==>\n",res)

#show the entire data of right dataset
res=p1index.join(p2index,how="right")
print("Right>>\n",res)

#show the entire data of left dataset
res=p1index.join(p2index,how="left")
print("Left>>\n",res)


#differance between  merge() joins using columns
# and join usually joins based on the indexing
