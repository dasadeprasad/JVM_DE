#Day6
#Set {} -- mutable data structure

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


#Set Operations

#1.Union (|) -- Unique elements from both sets
set1={1,2,3,3,4,5,5,6,56}
set2={2,23,43,56,87}

res=set1 | set2
#res=set1.union(set2)
print("Union:",res)

#2.Intersection (&) -- Common elements from both sets
#res= set1 & set2
res=set1.intersection(set2)
print("Intersection:",res)

#3.Difference (-) --  Elements from set1 which are not in set2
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


#Converting list into set

#converting into set
empid=['e101','e103','e104','e103']
newEmp=set(empid)
print("Set: ",newEmp)
print(type(newEmp))

#converting set into list
empid={'e101','e103','e104','e103'}
newEmp=list(empid)
print("List: ",newEmp)
print(type(newEmp))


#CaseStudy

CustId={101,102,102,103,104,105}
web_cust={101,102,102,103,104,105}
mob_cust={103,104,105,106,107}

print("Customers using both: ",web_cust & mob_cust)
print("All unique customers:", web_cust | mob_cust)
print("Customers using mobile only:", mob_cust - web_cust )
print("mob+web", web_cust ^ mob_cust)

#Set operations examplessss
A={1,2,3,4,5,6}
B={5,6,7,8,9,10}
C={9,10,11,12,13}


print("Union A B ", A | B )
print("Union B C ", B | C)
print("Intersection", A & B)
print("Diffr A:", A-B)
print("Diffr B:", B-A)
print("Diffr C:",C-A )
print("Symmetric Diffr:", A ^ B)

print("a b c", A |B & B | C)
print("a b c", (A | B) & (B | C))

