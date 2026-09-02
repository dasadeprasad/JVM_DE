#Day7
#Dictionary -- mutable data structure


Emp={'id':'101',
          'name':"jvm",
          'city':"Pune",
          'subjects':["python","sql","bigdata"]}
print(type(Emp))
print(Emp)


Emp1={"id":"201","name":"Aditya"}
Emp2={"id":"201","name":"mohit"}

print(Emp1)
print(Emp2)


#example

dict1={"brand": "Ford",
       "model": "Mustang",
       #"model": "GT",
       "year": 1964 ,
       "year": 1999 ,
       "Colors": ["Red","Black","White"]
       }

print("Dictionary=",dict1)

print("Brand :", dict1["brand"])

x=dict1["model"]
print(x)

x=dict1.get("model")
print(x)

x=dict1.keys()
print(x)

print(len(dict1))

