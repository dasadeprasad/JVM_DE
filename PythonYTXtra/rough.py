

"""
keys=[1,2,3,4,5]
values=['JVM','Institute','Pune','data','Engi']
std=dict(zip(keys,values))
keys=[6,7,8,9,10]
values=['University','Computer','Science','Department','CSE']
std.update(dict(zip(keys,values)))
print(std)
print(type(std))
"""

A = frozenset([1,2,3,4,5,6])
B = frozenset([5,6,7,8,9,10])

print("Union A B ", A | B )
print("Intersection ", A & B)
print("Diffr A: ", A-B)
print("Diffr B: ", B-A)
print("Symmetric Diffr: ", A ^ B)