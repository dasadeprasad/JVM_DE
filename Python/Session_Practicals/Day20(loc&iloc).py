#Day20


#loc

"""
import pandas as pd 

df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#print(df.head())

#for single cell
print("Single: ",df.loc[0,"device_id"]) 

#for selective rows
print("Selected:\n",df.loc[0:3,["device_id","brand"]])

#all
print("All------- \n",df.loc[:,["device_id","brand"]].head(10))


#iloc

import pandas as pd 
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#print(">>>>>",df.iloc[0,0]) #single
#print(" rows n cols \n",df.iloc[0:3,0:2]) #for rows n cols
print(">>>>\n",df.iloc[0:3,[2,4,6]]) #specific
print("---->>>\n",df.iloc[0:3,0:2])



#Data Filteringg

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

#show battery % less than 80%
print(df[df["battery_health_percent"]<80].head(5))

##or

res=df["battery_health_percent"]<80
print("battery health>>",res.head())

"""
#q2

import pandas as pd
df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

res=df[df["daily_usage_hours"]<8]
print(res.head(5))

res2=df[
    (df["daily_usage_hours"]<8) & (df["battery_health_percent"]<80)
       ]    
print("\n Usage+health >>>\n",res2)

