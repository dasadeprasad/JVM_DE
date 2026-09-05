#Day4
#List  [] ----- Mutable Data structure



#converting integer to bytearray

x=bytearray(144)
print('Byte Array data type:', type(x))
x[2]=3
print(x[2])


#List SLicing

student=['raj',10.5,22,'mohit',True]
print("Old List--",student)
print(student[0])
student[2]='JVM'
print("New List--",student)
print(student[2:4])
print(student[::-1])
print(student[0:5:2])


#length
student=['raj',10.5,22,'mohit',True]
print("Length of string --",len(student))

#Append,Insert,Extend,Remove,pop,clear,Del

student=['raj',10.5,22,'mohit',True]

student.append("pune")
print(student)

student.insert(2,"mumbai")
print(student)

student.extend(["JVM","Solapur","DE"])
print(student)

student.remove(22)
print(student)

#student.pop(2)
#print(student)

#student.clear()
#print("List Cleared",student)

#Delete
del student[1:3]
print("List Deleted",student)


# IN and NOT IN
print("JVM" in student)
print("JVM" not in student)


#Index
print(student.index("DE"))


#sorting #Sorted()
marks=[98,45,76,34,87]
print("OG List",marks)
marks.sort()
print("Sorted List",marks)
marks.sort(reverse=True)
print("Reversed List",marks)

#Reverse
marks=[98, 45, 76, 34, 87]
marks.reverse()
print("Reversed:",marks)

newlist=marks[::-1]
print("New List",newlist)
print("old List",marks)

#Nested List
data=[ [10,20], [40,50], [70,80] ]
print(data[0])
print(data[1][0])
print(data[-1])