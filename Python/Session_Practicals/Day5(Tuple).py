#Day5
#Tuple () --- Immutable data structure

#DS - Tuple SLicing

student=('raj',10.5,22,'mohit',True)
print("Old List--",student)
print(student[0])
#student[2]='JVM' ---# will raise an error because tuples are immutable
print("New List--",student)
print(student[2:4])
print(student[::-1])
print(student[0:5:2])

#length
student=('raj',10.5,22,'mohit',True)
print("Length of string --",len(student))


"""
#Tuple does not have:
append()
insert()
extend()

#Tuple does not support:
- remove()
- pop()
- clear()
"""

Std=('raj',10.5,22,'mohit',True)
print("STD List", Std)
del Std

#Searching in tuple - IN &  NOT IN
print("raj" in student)
print("Don" not in student)

#Sorting data in tuple - not Supported
#marks = (98, 45, 76, 34, 87)
#marks.sort()

#Sorted() Supports
#sorted() does not modify the original tuple.Instead, it returns a new list.

marks = (98, 45, 76, 34, 87)

print("main tuple:", marks)

newlist = sorted(marks)

print("new list:", newlist)
print("main tuple:", marks)

Newlist = sorted(marks, reverse=True)
print("Reversed=", Newlist)


#Nested tuple
#A tuple can contain another tuple.
data = (
    (10, 20),
    (40, 50))

print("-->",data[1][0])

#Note: Tuples can contain lists, and lists can contain tuples as well.

