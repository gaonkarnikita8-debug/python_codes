# import time


# def cache(func):
# 	def wrapper(*args, **kwargs):
# 		result = func(*args)
# 		return result
# 	return wrapper

# @cache
# def greeting(name, greet):
# 	print(f"{greet} ,{name}")

# greeting("Nikita", "Hello")

# class People:

# 	def __init__(self, name, gender):
# 		self.name = name
# 		self.gender = gender

# 	@staticmethod
# 	def get_name():
# 		return self.name

# p1 = People('Nikita', 'female')
# #p1.get_name() - error as get name is static method we cant call it through object

# People.get_name()

class customer:
	def __init__(self, name, role, address):
		self.name = name
		self.role = role
		self.address = address

	def print_address(self):
		print(self.address.city, self.address.pin)

	def greet(self):
		print("parent class")

class address(customer):
	def __init__(self, city, pin):
		self.city = city
		self.pin = pin

	def greet(self):
		print("child class")
		super().greet()

ad1 = address('Bangalore', 223344)
cust1 = customer('Anya', 'HR', ad1)

cust1.print_address()
ad1.greet()