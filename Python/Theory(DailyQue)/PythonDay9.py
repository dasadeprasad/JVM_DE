#Python Set

colors={"red","green","blue"}
print("OG Set:",colors)
colors.add("black")
print("Added color black:",colors)

colors.remove("blue")
print("Removed color Blue:",colors)

print("Length:",len(colors))


#2.python dictionaries

#Create a dictionary called car with the keys "brand", "model", "year" and values "Ford", "Mustang", 2024

car = {"brand" : "Ford",
       "model" : "Mustang", "year" : 2026}

# Print the value of the "model" key

print(car["model"])

# Add a new key "color" with the value "red"

car["color"] = "red"

# Remove the "brand" key using pop()

car.pop("brand")

# Print the dictionary

print(car)



# 3.if else

# Create a variable age with the value 20

age = int(input(("Enter your age: ")))

# Write an if statement that prints "Child" if age is less than 13
# Add an elif that prints "Teenager" if age is less than 18
# Add an else that prints "Adult"

if age < 13 :
  print("Child")
elif age <18 :
  print("teenager")
else:
  print("adult")



#While Loop
# Create a variable i with the value 0
i = 0

# Write a while loop that runs as long as i is less than 6
# Inside the loop: increment i by 1
# If i equals 3, use continue to skip that iteration
# Print i


while i < 6 :
  i = i + 1
  if i == 3 :
    print(i,"is skipped")
    continue

  print(i)  




# 5.for loop

# Create a list called fruits with: "apple", "banana", "cherry"
fruits = ["apple", "banana", "cherry"]
# Write a for loop that prints each item in fruits
# Use break to stop the loop when the item is "banana"
for i in fruits:
  if i == "banana":
    break
  print(i)  



# 6.what is function in python.
# Create a function called greet
# Add a parameter called name to the function
# Inside the function, print "Hello, " followed by the name parameter
# Call the function with the argument "Emil"

def greet(name):
  print(f"hello {name}")

greet("Adityaa")



# 7.what are objects?

from os import name
# Create a class called Person
# Add an __init__ method that takes name and age as parameters
# Add a method called greet that prints "Hello, my name is " followed by the name
# Create an object p1 of the class with name "John" and age 36
# Call the greet method on p1

# objects are instance of class

class Person :

  def __init__(self,name,age):
    self.name = name
    self.age = age

  def greet(self):
    print("Hello Mr./Mrs.", self.name,"!")

p1 = Person("Adityaaa",25)
print("Age:",p1.age)
print("Name:",p1.name)
p1.greet()



# 8.what are classes?

# classes are blueprint that we use to add real world ideas into the code

# Create a class Student with an __init__ that takes name and grade, and stores them as properties
# Create an object s1 with name "Anna" and grade "A"
# Print the grade of s1
# Change the grade of s1 to "B"
# Print the updated grade

class Student:
  def __init__(self,name,grade):
    self.name=name
    self.grade= grade

s1 = Student("prasad","A")
s1.grade = "B"
print("Updated Grade:",s1.grade) 


# 9.python array?

# Array is data type where values in it are of same data type
#Puython dont have in built array data type but we can use it by importing from numpy

import numpy as np

arr = np.array([1,2,3,4,5])

for i in arr:
  print(i)


# 10.python lambda?

# lambda is function without name

list1 = [("apple",100),("orange",200),("Mango",110),("Guava",120)]

value = lambda sample: sample[1][1] + sample[2][1]

print(value(list1))