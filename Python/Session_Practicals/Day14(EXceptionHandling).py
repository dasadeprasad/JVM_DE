#Day 14
#Exception Handling

a=9
try:
  print(a/0)

except:
   print("Error handled !!!")
   print("a=",a)

#output:
Error handled !!!
a= 9


#

try:
  num=int(input("Enter the first no:"))

except:
  print('Error in data')

else:
  print("You entered number:", num)

#output:
Enter the first no:12345
You entered number: 12345


#Built in exceptions

#1.Value error
try:
    age=int(input("Enter your current age:"))
    print("Your age",age)

except ValueError:
    print("Age must be a number")
else:
   print("")


#2.Type Error
try:


#Index Error
try:

	list1=[10,20,30]
	print(list1[9])
 
except IndexError:
	print("I  ndex not found")


#Key Error

std={
    "name":"JVM",
    "age":21
    }

try:
  print(std["city"])

except KeyError:  
 print(" Key not found")      



#File not Found error

try:
  fp=open("jvm.txt","r")

except FileNotFoundError:
 print("This file is not in list")





#Division operation using multiple exceptions

try:
  num=int(input("Enter ur age:"))
  num=100/num

except ValueError:
 print("Age must be number")

except ZeroDivisionError:
 print("Value can not be zero")

else:
 print("Age",num)

finally:
  print("--Finally--")

#output:
Enter ur age:0
Value can not be zero
--Finally--


#Code to generate a exception if user entered negative number

age=int(input("Enter your age:"))

if age<0:
   raise ValueError("Age can not be negative")
elif age==0:
   raise ValueError("Age can not be zero")
elif age<18 or age>85:
   print(age,"Age is not valid !!!")   
else:
 print("You entered valid Age:",age)


#output:
Enter your age:-5
ValueError: Age can not be negative
Enter your age:88
88 Age is not valid !!!


#Nested try except

try: 
  print("Outer try")
  try:
    x=10/0
  except:
    print("Exception Here")
except:
  print("Outer try")

#Output:
Outer try
Exception Here 



#Case Study

Sales=[
    {"Customer":"Amit","amount":200},
    {"Customer":"Raj","amount":150} ,
    {"Customer":"Adi","amount":550}  
     ]

try:
  print("Sales Data:",Sales) #Extraction

  finaldata=[]               #Transformation

  for row in Sales:
    amt= row["amount"]
    taxamt=amt*.10
    finalamt=amt+taxamt
    finaldata.append({"Customer":row["Customer"],"finalamt":finalamt})
    loaddata=finaldata      #Loading

except Exception as e:
    print("ETL has not completed!",e)  
else:
    print("ETL completed",loaddata)
finally:
    print("ETL finished")


#output:
Sales Data: [{'Customer': 'Amit', 'amount': 200}, {'Customer': 'Raj', 'amount': 150}, {'Customer': 'Adi', 'amount': 550}]
ETL completed [{'Customer': 'Amit', 'finalamt': 220.0}, {'Customer': 'Raj', 'finalamt': 165.0}, {'Customer': 'Adi', 'finalamt': 605.0}]
ETL finished 

