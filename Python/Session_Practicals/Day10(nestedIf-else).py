#Day10
#Nested If else

a=11
b=22
c=33

if a>b:
  if a>c:
    print("a is big")
  else:
    print("c is big")
else:
  if b>c:
   print("a is big ")
  else:
   print("c is big")


#case study

usr=(input("Enter USername:"))
pwd=(input("Enter PAssword:"))


if usr=="jvm":
  if pwd=="jvm123":
    print("Login Successful")
  else:
    print("Incorrect Password")
else:
  print("Invalid Username")


#ETL 
#Que 

Std=[["Rupesh",90],["Anjali",85],["Kumar", 30]]

print("List:", Std)
stu1 = Std[0]
stu2 = Std[1]
stu3 = Std[2] #extract

if stu1[1] >= 0 and stu1[1] <= 100:
    if stu1[1] >= 40:
        stu1.append("pass")
        if stu1[1] >= 75:
            stu1.append("excellent")
    else:
        stu1.append("fail")
else:
    print("marks are not valid")
print(stu1)



#Loops
#for 
#while
#(start:stop:incr/decr)

"""
marks= [100,40,50,60,45]
marks_FZ= frozenset(marks)
for var in marks:
    print(var)

"""

std={
   "name":"Prasad",
   "age":25,
   "course":"Python"
    }
print("Dict:",std)

for key in std.keys():
  print(key)
for val in std.values():
  print(val)
for res in std.items():
 print(res)




#case study

order1=[100,190,230,550,900]

for sale in order1:
  if sale>500:
   print("Max sale:",sale)
  else:
   print("Min sale:",sale)



#Range
#range(start:stop:step)

#for var in range(10):
#print(var)

for var in range(2,21,2):
 print(var)


#que1

for var in range(51,99,9):
  print(var)

for i in range(6,61,6):
  print("\n",i)



#Q2 even no betn 90 - 101

for i in range(90,101):
  if i % 2 == 0:
        print(i," is Even")
  else:
      print(i,"is Odd No")



#Q3 odd no betn 131 to 140

for i in range(131,140,1):
  if i % 2 != 0:
        print(i," is odd ")
  else:
      print(i,"is Even")



#sum of list

sum=0
for var in range(0,11,2):
    sum+=var
    print(var)
print("Sum is:",sum)      



######  Nested For loop

for outer in range(3):
  for inner in range(2):
   print (outer,inner)

  #print("Outer",outer)

o/p:

0 0
0 1
1 0
1 1
2 0
2 1


# Print table from 2 - 5

for i5 in range(2,6,1):
     for i2 in range(1,11,1):
        print(i5*i2,end=" ")
     print("\t")