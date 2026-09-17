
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