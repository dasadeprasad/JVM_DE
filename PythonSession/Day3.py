print("Day 3 of Python Session")


#String
name ='Jvm\'s Institute'
print(name)
name= "Jvm's Institute"
print(name)
name= """Jvm's Institute
Pune """
print(name)


#String Indexing

name ="Jvm's Institute"
print(name[0])
print(name[1])
print(name[2])
#last
print(name[-11])


#string slicing
name="JVM Pune"
print(name[0:4])
print(name[4:9])
print("Length of string ==",len(name))


#String Reversal
name="JVM Pune"
print(name[::-1])


#string func
name="jVm pUnE"
name1="jvm PUNE"
print(name.upper())
print(name.lower())
print(name.capitalize())
print(name1.title())
print(name1.swapcase())

#Strip func
name="     !!! JVM Institute  !!!"
print(name)
print(name.strip())
print(name.lstrip())
print(name.rstrip())

#replace
name="JVM Pune"
print(name)
print(name.replace("Pune" , "mumbai"))

#split
name="Pratik,Raj,Mohit"
print(name.split())

#Join
name=["Pratik","Raj","Mohit"]
print("-".join(name))

#Find
name="JVM Mumbai"
print(name.find("V"))
print(name.count('M'))

#startswith and Endswith
print(name.startswith('J'))
print(name.endswith('i'))


#Example

data="    Pratik,aditya,mohit      "

print(data.strip())
print(data.split())
print(data[3:10].upper())
print(data[3:10].title())

