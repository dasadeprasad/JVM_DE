


#If Else
print("-----------helllo-------------")

a=550
b=698
if a>b :
  print("A is bigger ", a)
else:
  print("B is bigger", b)


"""
x=66.5
y=66
if x<=y:
  print(x, 'x is lessthan y')
elif x>y:
    print(x, 'x is greater ')
else:
    print(y, 'y is greater')


#short hand if else

x=111
y=111
print('X and Y are Equal') if x==y  else print('x is greater') if x > y else print("Y is greater")


#loops
v_range=range(5)
print(v_range)

for a in v_range:
  print(a)



#break - stops entire loop

li=['apple','banana','jack','cherry','grapes','mango']
print(li)
for x in li:

  if x=='cherry':
    continue
  print(x, "")
  print("---")


#continue - skips and continues

for i in range(10):
  if i%2==0:   #if i in [2,5,7,9]:
   continue#break
  print(i)

"""

#while loop

i=0
while i<10:
   i+=1
   if i==5:
    print("skipping 5")
    continue
   print(i)
   if i==8:
    break

print(i)  