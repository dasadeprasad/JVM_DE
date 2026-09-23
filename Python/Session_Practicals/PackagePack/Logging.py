from importlib.resources import files

import pandas as pd
import logging


df = pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\laptop_battery_health_usage_updated.csv")

logging.basicConfig(filename="Data_ingestion__log.txt",
                    level=logging.INFO,force=True)

res=df['usage_type']=df['usage_type'].sum()
df['usage_type']=df['usage_type'].fillna("Unknown")
logging.info(f"{res} Missing values replaced with Unknown ")
print(df["usage_type"].head())
files.download("Data_ingestion_log.txt")