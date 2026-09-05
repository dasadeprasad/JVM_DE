#Nested Functions

from webbrowser import get


def outer_function():
    print("I'm outer")

    def nested_function():
        print("I'm inner")

    nested_function()

outer_function()

#output:
I'm outer
I'm inner


#Recursive funtion

def fact(n):
    if n==0:  #base condn
       return 1
    else:
       return n*fact(n-1) #recursive case

n=int(input("Enter No to get factorial:"))
print("Factorial:",fact(n))


#output
Enter No to get factorial:5
Factorial: 120

#question
#Data pipeline recieves data from difft sources same recorrds
#have missing name, invalid ages, dup emails
#clean the data

cust=[
    {"name":"  Raj" , "email":"RAJ@gmail.com", "age": 24},
    {"name":"Sam" , "email":"sam@gmail.com", "age": 22},
    {"name":"Adi" , "email":"adi@gmail.com", "age": 2},
    {"email":"adi@gmail.com", "age": -18},
    {"name":"Ank" , "email":"ank@gmail.com" }
    ]

print(cust[2])

#output:
{'name': 'Adi', 'email': 'adi@gmail.com', 'age': 2}     


def cleanData(cust):
    CleanedData=[]
    for c in cust:
        if "name" not in c or "email" not in c or "age" not in c:
            print("Invalid record:",c)
            continue
        if c["age"]<0 or c["age"]>100:
            print("Invalid age:",c)
            continue
        c["name"]=c["name"].strip()
        c["email"]=c["email"].lower()
        print("Valid record:",c)
        CleanedData.append(c)
    return CleanedData

cust=[
    {"name":"  Raj" , "email":"RAJ@gmail.com", "age": 24},
    {"name":"Sam" , "email":"sam@gmail.com", "age": 22},
    {"name":"Adi" , "email":"adi@gmail.com", "age": 2},
    {"email":"adi@gmail.com", "age": -18},
    {"name":"Ank" , "email":"ank@gmail.com" }
    ]        

result=cleanData(cust)
print("Cleaned Data:", result)


#output:
"""
Valid record: {'name': 'Raj', 'email': 'raj@gmail.com', 'age': 24}
Valid record: {'name': 'Sam', 'email': 'sam@gmail.com', 'age': 22}
Valid record: {'name': 'Adi', 'email': 'adi@gmail.com', 'age': 2}
Invalid record: {'email': 'adi@gmail.com', 'age': -18}
Invalid record: {'name': 'Ank', 'email': 'ank@gmail.com'}
"""



#Lamda Function

def square(a):
 return a*a

square(5)
res=lambda x:x*x
print("Square of 5:",res(5))

#output:
Square of 5: 25

x=int(input("Enter No:"))
y=int(input("Enter No:"))

res=lambda x,y:x+y

print("Sum of",x,"and",y,"is:",res(x,y))
#print("-->",res(20,20))

#output:
Enter No:10
Enter No:20
Sum of 10 and 20 is: 30



# Even odd using lambda

x=int(input("Enter No:"))

res=lambda x:"even no" if x%2==0 else "odd no"

print(res(x))


#Map and Filter()
#map() -- used in data transformation in ETL


num=[1,2,4,5]
res= list(map(lambda x:x**2,num))
print(res)

#output:
[1, 4, 16, 25]


#Map for data transformation of the string

lst=["Aditya    ","Sam","    Ank","Mak"]
print("List:",lst)

res=list(map(str.upper,lst))
res=list(map(str.strip,lst))

lam=list(map(lambda x:x.strip().upper(),lst))
lam=list(map(lambda x:x.strip(),lst))
print("Map",res)
print("Lambda",lam)

#output:
List: ['Aditya    ', 'Sam', '    Ank', 'Mak']
Map ['ADITYA    ', 'SAM', '    ANK', 'MAK']
Lambda ['Aditya', 'Sam', 'Ank', 'Mak']


# Filter()

#write python code to print even no only from list
#and print square of the odd no's

num=[11,20,334,2425,56]
res=list(filter(lambda x:x%2==0,num))
print("Even no list:",res)

res1=list(filter(lambda x:x%2!=0,num))
print("Odd no's:",res1)
print("Odd No 'squares' :",
      list(map(lambda x:x**2,res1)))

#output:
Even no list: [20, 334, 56]
Odd no's: [11, 2425]
Odd No 'squares' : [121, 5880625]


