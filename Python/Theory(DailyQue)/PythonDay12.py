#1. Create a class representing a Circle

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

    def circumference(self):
        return 2 * 3.14 * self.radius


c = Circle(5)

print("Area:", c.area())
print("Circumference:", c.circumference())

# Output:

# Area: 78.5
#Circumference: 31.400000000000002


#2. Create a Person class

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name =", self.name)
        print("Age =", self.age)

p = Person("Aditya", 22)
p.display()

#output:
Name = Aditya    
Age = 22


#3 Create a Calculator class

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        return a / b

c = Calculator()
print("Addition =", c.add(10, 5))
print("Subtraction =", c.subtract(10, 5))
print("Multiplication =", c.multiply(10, 5))
print("Division =", c.divide(10, 5))

output:
Addition = 15
Subtraction = 5
Multiplication = 50
Division = 2.0


#4 Create a class that represents a Shape

class Shape:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Shape =", self.name)

s = Shape("Circle")
s.display()

output:
Shape = Circle


#5. Convert two lists into a dictionary

keys = ["name", "age", "city"]
values = ["Rahul", 22, "Pune"]

data = dict(zip(keys, values))
print(data)

# Output:
#{'name': 'Rahul', 'age': 22, 'city': 'Pune


#6. Merge two Python dictionaries into one

dict1 = {"a": 10, "b": 20}
dict2 = {"c": 30, "d": 40}

result = {**dict1, **dict2}
print(result)

# Output:
#{'a': 10, 'b': 20, 'c': 30, 'd': 40}   

#7. Print the value of key 'history' from the given dictionary

student = {
    "name": "Rahul",
    "age": 22,
    "history": 85
          }

print(student["history"])

# Output:
# 85


#8. Initialize dictionary with default values

keys = ["a", "b", "c", "d"]
default_value = 0

data = dict.fromkeys(keys, default_value)
print(data)

# Output:
#{'a': 0, 'b': 0, 'c': 0, 'd': 0}



# 9. Create a dictionary by extracting keys from a given dictionary

student = {
    "name": "Aditya",
    "age": 22,
    "city": "Pune",
    "marks": 85
         }

keys = ["name", "city"]
result = {key: student[key] for key in keys}
print(result)

output:
{'name': 'Aditya', 'city': 'Pune'}


#10. Delete a list of keys from a dictionary

student = {
    "name": "Aditya",
    "age": 23,
    "city": "Pune",
    "marks": 85
}

keys_to_delete = ["age", "marks"]

for key in keys_to_delete:
    student.pop(key, None)

print(student)

# Output:
{'name': 'Aditya', 'city': 'Pune'}


#11. Check if a value exists in a dictionary

student = {
    "name": "prasad",
    "age": 25,
    "city": "Pune"
         }

value = "Pune"

if value in student.values():
    print("Value exists")
else:
    print("Value does not exist")


#12. Rename key of a dictionary

student = {
    "name": "Rahul",
    "age": 22,
    "city": "Pune"
}

student["location"] = student.pop("city")
print(student)


#13. Get the key of a minimum value from the following dictionary

data = {
    "a": 50,
    "b": 20,
    "c": 80,
    "d": 7
}

for n in data:
    if data[n] == min(data.values()):
        print("Key with minimum value =", n, ":", data[n])
        break


#                 OR

data = {
    "a": 50,
    "b": 20,
    "c": 80,
    "d": 10
     }

min_key = min(data, key=data.get)
print("Key with minimum value =", min_key)


#14. Change value of a key in a nested dictionary

student = {
    "name": "Rahul",
    "details": {
        "age": 22,
        "city": "Pune"
    }
}

student["details"]["age"] = 25
print(student)