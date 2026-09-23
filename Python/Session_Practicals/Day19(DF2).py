#Day19

#Organising data

import pandas as pd

#data loading

df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\Car_Data.csv")
print(df.head())

#data inpection

print("Shape--",df.shape)
print("Information::",df.info())
print("Null Data",df.isnull().sum())


#clean Column

df.columns=(df.columns.str.strip().str.lower().str.replace(" ","_"))
print(df.columns)


#handling missing values

import pandas as pd

df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\Car_Data.csv")
df=df.replace(["na","NaN","?","Null","n"],pd.NA)
print(df.head(5))


#remove duplicates
import pandas as pd

df=pd.read_csv("/content/sample_data/Car_Data.csv")

df=df.drop_duplicates()
print(df)

textcol=["Brand","Color"]
for col in textcol:
       #df[col]=(df[col].str.strip().str.upper())
        df[col]=(df[col].str.strip().str.lower())
print(df)



#fill missing values
import pandas as pd

df=pd.read_csv("/content/sample_data/Car_Data.csv")

num_col=["year","Mileage","Price"]
#for i in num_col:
#    df[i]=df[i].fillna(df[i].mean())
    
    # or #
df["Brand"]=df["Brand"].fillna("UnKnown")
print(df)   


#handling invalid price

#handling invalid price

import pandas as pd

df=pd.read_csv("/content/sample_data/Car_Data.csv")

df.loc[df["Price"]<0,"Price"]=0
print(df)
#orr

df['Price']=pd.to_numeric(df['Price'],errors='coerce')
df['Price']=df['Price'].astype('int64')  
print(df.head(10))


#reset Index
df=df.reset_index(drop=True)

#validate

print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.head())
