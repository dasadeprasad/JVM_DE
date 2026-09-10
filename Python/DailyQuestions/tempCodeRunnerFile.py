
# Encapsulation:
#It is the process of binding data members and methods together in a single unit called class. It is also known as data hiding. In encapsulation, the data members of a class are hidden from other classes and can be accessed only through the methods of their current class. This is done to protect the data from unauthorized access and modification.


class Customer:
	def __init__(self,cid,name,email,salary):
		self.cid=cid
		self.name=name
		self.email=email
		self.__salary=salary

	def get_salary(self):
		return self.__salary

	def set_salary(self,salary):
		if salary>=0:
			self.__salary=salary
		else:
			print("invalid salary")
   
cust=Customer(101,"prasad","prasad@gmail.com",50000)
print("name=",cust.name)
print("email=",cust.email)
print("salary=",cust.get_salary())
cust.set_salary(70000)
print("updated salary=",cust.get_salary())