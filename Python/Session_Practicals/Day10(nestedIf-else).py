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
stu3 = Std[2]

#extract

if stu1[1] >= 0 and stu1[1] <= 100:
    if stu1[1] >= 40:
        stu1.append("pass")
        if stu1[1] >= 75:
            stu 1.append("excellent")
    else:
        stu1.append("fail")
else:
    print("marks are not valid")
print(stu1)


