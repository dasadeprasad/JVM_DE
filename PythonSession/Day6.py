#Day6
#Set is mutable

print("Day 6 of Python Session")

#Set is mutable

"""
set1={1,2,2,3,3,3,4,5}
print(set1)
print(type(set1))

set2={}
set2=set()
print(type(set2))

#duplicate
empid={'e101','e102','e103','e104'}
newEmp=set(empid)
print(newEmp)
"""
#add
set1={1,2,3,4}
print("Set = ",set1)
set1.add(88)
print("Added 1 new:",set1)

set1.update([11,22,33,44])
print("updated no's", set1)

#remove
set1.remove(88) 
print("Removed one no:",set1)

#to avoid keyError 
#discard
set1.discard(999)
print("Discarded No:", set1)

#pop
set1.pop()
print("Popped random no:",set1)

#clear
#set1.clear()
#print("Cleared Set:",set1)

#No existing or not -- In and Not IN 
print(2 in set1)
print(2 not in set1)

#length of set
print("Length of Set:",len(set1))

############################################
#Set Operations 

#1.Union (|)
set1={1,2,3,3,4,5,5,6,56}
set2={2,23,43,56,87}

res=set1 | set2
#res=set1.union(set2)
print("Union:",res)

#2.Intersection (&) 
#res= set1 & set2
res=set1.intersection(set2)
print("Intersection:",res)

#3.Difference (-) 
res=set1 - set2 
#res=set1.difference(set2)
print("Difference:",res)

#4.symmetric diffr () - common ones are removed
res=set1 ^ set2
#res=set1.symmetric_difference(set2)
print("Symmetric Difference:",res)

#5.SubSet
set3={88,99}
set4={1,2,88,99}
res=set3.issubset(set2)
print("SubSet:",res)

#6.SuperSet
res=set4.issuperset(set3)
print("SuperSet:",res)

#7.Disjoint - when 2 have no common elements
set3={88,99}
set4={1,2,3,4}
res=set3.isdisjoint(set4)
print("Disjoint:",res)



