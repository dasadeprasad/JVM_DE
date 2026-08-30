#Day7
#frozen Set () - Immutable data structure

fz=frozenset([1,2,3])
print(type(fz))
print(fz)

"""
#Add
fz.add(88)
print("Added 1 new:",fz)

#update
fz.update([11,22,33,44])
print("updated no's", fz)

#remove
fz.remove(1)
print("Removed one no:",fz)


#to avoid keyError
#discard
fz.discard(999)
print("Discarded No:", fz)

#pop
fz.pop()
print("Popped random no:",fz)

#clear
fz.clear()
print("Cleared FrozenSet:",fz)

"""
#No existing or not -- In and Not IN
print(2 in fz)
print(1 not in fz)

#length of set
print("Length of Set:",len(fz))


fz1=frozenset([1,2,3,4,5])
fz2=frozenset([3,4,5,6,7])

print("Frozen set 1 ",fz1)
print("Frozen set 1 ",fz2)

#issubset, issuperset, isdisjointset
print(fz1.issubset(fz2))
print(fz1.issuperset(fz2))
print(fz1.isdisjoint(fz2))


#Union, Intersection, Difference, Symmetric Difference
A = frozenset[1,2,3,4,5,6]
B = frozenset[5,6,7,8,9,10]

print("Union A B ", A | B )
print("Intersection", A & B)
print("Diffr A:", A-B)
print("Diffr B:", B-A)
print("Symmetric Diffr:", A ^ B)


#Case Study
#Froxen is only the DS which do not follows order

emp1=frozenset(['java','python','sql'])
emp2=frozenset(['java','sql','python','javascript'])

print("Emp1:",emp1)
print("Emp2:",emp2)

if emp1==emp2:
    print("Both have the Same skills")
else:
    print("They have Different skills")

