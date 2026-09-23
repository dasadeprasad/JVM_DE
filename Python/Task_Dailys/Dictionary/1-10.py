#Dictionary -- * 15–20 questions

#1. Write a Python script to sort (ascending and descending) a dictionary by value.

my_dict = {'apple': 50, 'banana': 20, 'cherry': 80, 'date': 10, 'fig': 65}

print(my_dict)

#sort asc
ASC_sort=dict(sorted(my_dict.items(),key=lambda item:item[1]))

#sort dsc
DSC_sort=dict(sorted(my_dict.items(),key=lambda item:item[1],reverse=True ))

print("Ascending:",ASC_sort)
print("Descending", DSC_sort)




#2.
# Write a Python script to add a key to a dictionary.

d={0:10,1:20}

print(d)

d.update({2:30})

print("updated:",d)


#3.
#Write a Python script to concatenate the following dictionaries to create a new one.

dic1 = {1: 10, 2: 20}
dic2 = {3: 30, 4: 40}
dic3 = {5: 50, 6: 60}

dic4={}

for d in (dic1,dic2,dic3):
    dic4.update(d)

print("Concated:",dic4)


    

#4
# Write a Python program to check whether a given key already exists in a dictionary

d = {1: 10, 2: 20, 3: 30, 4: 40, 5: 50, 6: 60}

def keyPresent(x):

    if x in d:
     print("Key present in Dict")

    else:
      print("Key not present ")

keyPresent(6)


#5
# Write a Python program to iterate over dictionaries using for loops.

d={ 'a':20,'b':30,'c':40 }

for x in d.items():
   
   print("-> ",x)


#6
# Write a Python script to generate 
# and print a dictionary that contains a number (between 1 and n) in the form (x, x*x).

n=int(input("Input no:"))

d=dict()

for x in range(1, n+1):
   d[x]=x*x

print(d)   



#7
# Write a Python script to print a dictionary where the keys are numbers
# between 1 and 15 (both included) and the values are the square of the keys.

d=dict()

# Iterate through numbers from 1 to 15 (inclusive)
for x in range(1,8):

   d[x] = x ** 2

print(d)


#8
# Write a Python script to merge two Python dictionaries.

d1={'a':100,'b':200}
d2={'x':100,'y':200}

d=d1.copy()

d.update(d2)

print(d)



#9
# Write a Python program to iterate over dictionaries using for loops.

d={'Red': 1, 'Green': 2, 'Blue': 3}

for color_key,value in d.items():
 print(color_key,'key:',d[color_key])   


#10
#Write a Python program to sum all the items in a dictionary.

dict1={'data1': 100, 'data2': -54, 'data3': 247}

res=sum(dict1.values())

print (res)


