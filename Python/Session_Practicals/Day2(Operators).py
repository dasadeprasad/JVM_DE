#code for operator's(Relational and logical)
a=10
b=-20
print("a>b" " is", a>b)
print("a<b" " is", a<b)
print("a>=b" " is", a>=b)
print("a<=b" " is", a<=b)
print("a==b" " is",a==b )
print("a!=b is", a!=b)

a=10
b=20
print("==> ", a>=12 and b<=12)
print("==> ", a<=12 or b>=12)
print("==> ", not(a<=12 and b>=12))
print("==> ", not(a>=12 or b<=12))

#Realtime Scenario
EmpSal=30000
exp=3

print("Increased Salary of employee:", EmpSal+5000)
print("checking salary is greater than 25k or not is = ", EmpSal>25000)
print("checking the exp is atleast 2Years =", exp>=2)
print("final condition is =", EmpSal>25000 and exp>=2)


#TypeConversion types- Implicit-Auto
a=10
b=10.2
res=a+b
print(" Addition ==>", res)


#TypeConversion types- Explicit-
a="10"
print("data type of a =", type(a))
a=int(a)
print("data type of a = ",type(a))

#CaseStudy on TypeCon

name1="Raj"
age1="25"
sal1=30000
name2="Mohit"
age2="30"
sal2=40000

print("Name:",name1, "| Age", int(age1) ,"|salary=" , float(sal1) )
print("Name:",name2, "| Age", int(age2) ,"|salary=" , float(sal2) )

#PreDefined
a=10
b=a
print(id(a))
print(id(b))
