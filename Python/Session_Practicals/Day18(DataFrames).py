#Data Frames

#Creating data Frame

import pandas as pd

data={"name":["Aditya","Sam","Om"],
      "age":[25,24,25],
      "City":["Solapur","pune","pune"],
      "course":["python","SQL","PySpark"]
      }

#print(data)

df=pd.DataFrame(data)
print(data)


#creating df with index

import pandas as pd

data={"name":["Aditya","Sam","Om"],
      "age":[25,24,25],
     }

df=pd.DataFrame(data,index=["s1","s2","s3"])
print(df)

#shape rows:cols
print("Shape",df.shape)
#or
print("Rows:",df.shape[0]) #for rows
print("Cols:",df.shape[1]) #for columns
print("length:",len(df))  #length
print("Info: \n",df.info()) #complete Info
print("Description: \n",df.describe()) #description


# Head() - shows first 5 rows
# Tail() - shows last  5 rows

import pandas as pd

data={"name": ["Raj", "Mohit", "Shyam","Sam"],
      "age": [21, 22, 20,24],
      "city": ["Pune", "Mumbai", "Nashik","MP"],
      "course": ["Python", "SQL", "PySpark","Java"]}

df=pd.DataFrame(data)
print("Series: \n",df["city"])  #returns series
print("\n",df[["city","age"]])
print("\n",df.iloc[0:3])

# for accesing the lable data
print("\nName(0)--->",df.loc[0,"name"]) #loc


print("\nCourse[3]", df.iloc[0,3])      #iloc



#filtering

# for single condn
res=df[df["age"]>21]
print("\n Valid Age:\n",res)

#for multiple condn

res2=df[(df["age"] >= 21) & (df["age"]<25)]
print("\n Valid Age:\n",res2)