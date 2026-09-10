#Inheritance ()Day15)

class Base:
  def __init__(self,val1,val2):
    self.val1=val1
    self.val2=val2
 
  def add(self):
    print("Addition is:",self.val1+self.val2)

class Derived(Base):
 def sub(self):
  print("Subtraction is:",self.val1-self.val2)


d1=Derived(10,5)
d1.add()
d1.sub()

#Day16
#Types of Inheritance

#Hybrid Exmaple

class Data:
    def __init__(self,data):
        self.data=data
class Cleaning(Data):
    def clean(self):
        self.data=[row for row in self.data if row ["marks"] is not None
        ]
class Validation(Data):
    def validate(self):
        #row["marks"]>=0 and row["marks"]<=100
        self.data=[row for row in self.data
                   if 0<=row["marks"]<=100]
class Finaldata(Cleaning,Validation):
    def process(self):
        self.clean()
        self.validate()
        return self.data
data=[ {"name": "Anjali", "marks": 85},
       {"name": "Rahul", "marks": None},
       {"name": "Priya", "marks": 192}]
obj=Finaldata(data)
result=obj.process()
print("",result)

#Multiple Inheritance

# Parent Class 1
class Basic:
    def add(self, x, y):
        return x + y

    def subtract(self, x, y):
        return x - y

# Parent Class 2
class Advanced:
    def multiply(self, x, y):
        return x * y

    def divide(self, x, y):
        if y == 0:
            return "Error! Division by zero."
        return x / y

# Child Class: Inherits from BOTH parent classes
class Calculator(Basic, Advanced):
    def run(self):
        print("--- Multiple Inheritance Calculator ---")
        # Accessing methods from Basic
        print(f"Addition: {self.add(10, 5)}")
        print(f"Subtraction: {self.subtract(10, 5)}")

        # Accessing methods from Advanced
        print(f"Multiplication : {self.multiply(10, 5)}")
        print(f"Division : {self.divide(10, 5)}")

#if __name__ == "__main__":

calc = Calculator()
calc.run()


#Polymorphism

class Dog:
	def sound(self):
		print("barking")
class Cat:
	def sound(self):
		print("meows")

def makesound(animal):
	animal.sound()

d=Dog()
c=Cat()

makesound(d)
makesound(c)


