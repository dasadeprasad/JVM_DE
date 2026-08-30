#Day5
#Tuples

print("Day 5 of Python Session")


#Creating a tuple
student = ("Adi","Bob","JVM", "Cat", "Don")

print(student)
print(type(student))

student1 = ("raj", 10.5, 22, "mohit", True)
print(student1[2])
# student1[2] = "jvm"  # This line will raise an error because tuples are immutable

print(student[2:4])
print(student[::-1])
print(student[0:5:2])


#length
student=('raj',10.5,22,'mohit',True)
print("Length of string --",len(student))

#Append
# student.append("pune")  # This line will raise an error because tuples are immutable

#searching elements
print("JVM" in student)  #True or false
print("mvc" not in student) #true or false

print(student.index("Cat"))  #index of element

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
#Deleting a tuple
Std=('raj',10.5,22,'mohit',True)
print("STD List", Std)
del Std

#Searching in tuple - IN NOT IN
print("raj" in student)
print("Don" not in student)

#Sorting data in tuple - not Supported
#marks = (98, 45, 76, 34, 87)
#marks.sort()

# Sorted() Supports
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