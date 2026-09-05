#Day9
#Control Structures


#If-else

"""
a=(int(input("Please enter value of a:")))
print("Value of a:", a)

if a>30:
  print("a is greater than 30")
else:
  print("a is smaller than 30 ")
"""

a=10
b=20

if a>b:
  print("a is bg")
else:
  print("b is big")  



#que1
#Avg of marks 

sub1=int(input("Please enter marks for subject1:"))
sub2=int(input("Please enter marks for subject2:"))
sub3=int(input("Please enter marks for subject3:"))

total=sub1+sub2+sub3
avg=total/3
print("Average of Marks:",avg)

if avg>70:
 print("Student has passed")
else:
  print("Student has failed")


#Q2
#Positiive negative

n=-10
if n>0:
 print("number is positive")
else:
 print("number is negative")


#Q3
#Even/odd

n=24

if n%2==0:
 print("Number is even")
else:
 print("number is odd")



#Q4
#Voting

age=23

if age>18:
  print("Person is eligible for voting")
else:
  print("person is not eligible for voting") 


#elif -- if else if

a=10

if a==5:
    print("A is equal to 5")

elif a==10:
    print("A is equal to 10") 

else:
    print("A is not equal to 5 or 10")



#example 
#salary ranking

s1=int(input("Enter Salary"))

if s1>70000 and s1<95000:
 print("Salary is in Top rank")

elif s1>=50000 and s1<70000:
 print("Salary is in Middle rank")

else:
  print("Salary is in Bottom rank")



#Que
#Grade of student

sub1=int(input("Please enter marks for subject1:"))
sub2=int(input("Please enter marks for subject2:"))
sub3=int(input("Please enter marks for subject3:"))

total=sub1+sub2+sub3
avg=total/3
print("Average of Marks:",avg)

if avg >75:
 print("Student passed with A grade")

elif avg>60 and avg<75:
 print("Student passed with B grade")

elif avg>50 and avg<60:
 print("Student passed with C grade")

else:
  print("Student has failed")





