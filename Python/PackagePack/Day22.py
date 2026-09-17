
#Day22
#Package
"""
import add

r=add.addition(10,20)
print("Result >>>",r)
"""


#LOGGING

import pandas as pd
import logging
df=pd.read_csv("/content/sample_data/laptop_battery_health_usage_updated.csv")
#print(df.head(2))
logging.basicConfig(filename="data_ingestion_log.txt",
                    level=logging.INFO,force=True)
res=df["usage_type"] = df["usage_type"].isna().sum()

df["usage_type"] = df["usage_type"].fillna("Unknown")

logging.info(f"{res}missing value replaced with the unknown")

print (df["usage_type"] .head(5))

files.download("data_ingestion_log.txt")