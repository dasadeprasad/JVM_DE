#Day 8

#dict={} -- Mutable data structure

#print(dict)
#print(type(dict))

students={"name":"JVM", "age":20}
print(students)

#add
students["course"]="python"
print(students)

#updating value
students["age"]=22
print(students)

#add and update
students["city"]="Pune"
students["age"]=30
print(students)

#delete
#del students["age"]
#print(students)

#pop()
#val=students.pop("city")
#print(val)
#print(students)

#popitem()
students.popitem()
print(students)

#clear()
#students.clear()
#print(students, "---Cleared Dict---")


#keys
print(students.keys())

#values
print(students.values())
print("List:", list(students.values()))

#items
items=students.items()
print(items)

print(students.items())

##existance of keys
std={'name': 'JVM', 'age': 30, 'course': 'python', 'city': 'Pune'}
print("Dictionary", std)
print("city"in std)
print("Length:",len(std))


#Nested Dictionary
std1={"name":"JVM",
        "details": {"age":20,"city":"pune"},
      "age":25,"city":"Pune","course":"java"}
print("Std1:",std1)

print("Nested dict value: ", std1["details"]["city"])



#update
std1.update({"age":24,
             "course":"Python"})

print(std1)
std1.update({"details":
             {
                 "age":24,
                 "city":"Mumbai"
             }
            })
std1["details"].update({"age":26})
print(std1)

#Copy()

std2=std1.copy()
print("Std2:",std2)

#dict
print(type(std2))


#Zip--it will combine data of list into form of dict

keys=[5,2,3,4,1]
values=['JVM','Institute','Pune','data','Engi']

"""
std=dict(zip(keys,values))
print(data)
print(type(std))
"""

#Fromkeys()
std=dict.fromkeys(keys)
print(std)

#Sorted()
print(sorted(std))


#Case Study
std={
    "name":"JVM",
     "age":20,
     "city":"Pune"
    }
print(std)

std["course"]="Java"
print("New Field Added",std)


std.update({"age":30, "course":"python"})
std["age"] = 21
print("Age Updated",std)

del std["city"]
print("Deleted: ",std)

