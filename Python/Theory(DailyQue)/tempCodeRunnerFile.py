class Person :

  def __init__(self,name,age):
    self.name = name
    self.age = age

  def greet(self):
    print("Hello Mr./Mrs.", self.name,"!")

p1 = Person("Adityaaa",25)
print(p1.age)
print(p1.name)
p1.greet()