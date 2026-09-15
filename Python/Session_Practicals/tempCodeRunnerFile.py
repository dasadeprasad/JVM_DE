import pandas as pd

df=pd.read_csv("F:\JVM_DE_Git\JVM_DE\Python\Session_Practicals\Car_Data.csv")
df=df.replace(["na","NaN","?","Null","n"],pd.NA)
print(df.head(5))
#remove duplicates
df=df.drop_duplicates()
print(df)

textcol=["Brand","color"]
for col in textcol:
        df[col]=(df[col].str.strip().str.lower())
print(df)