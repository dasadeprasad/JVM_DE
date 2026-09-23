
#Method Overloading

class calculator:
  def add(self,a,b,c=0):
        return a+b+c
  
obj=calculator()
print(obj.add(10,20))
print(obj.add(10,20,30))


#Method Overriding

class Dog:
	def sound(self):
		print("barking")
class Cat(Dog):
	def sound(self):
		print("meows")

d=Dog()
c=Cat()
d.sound()
c.sound()


#Case Study

class Student():  
  def process(self):
     print("Processing of data")

class PassStudent(Student):
  def process(self):
    marks=89
    print("Marks=",marks)
    print("Pass")

class FailStudent(Student):
  def process(self):
    marks=34
    print("Marks=",marks)
    print("Fail")

stddata= [ PassStudent(), FailStudent() ]

for Student in stddata: 
    Student.process() 


#message passing

class pract:
  
  def display(self,name):
   print("My name:",name)

obj=pract()
obj.display("Aditya")
