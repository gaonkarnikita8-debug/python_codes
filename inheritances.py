class Animals:
	def __init__(self):
		print("Animal class")

	def Animal_routine(self):
		print("I walk, run , play , eat and sleep")

class Dog(Animals):
	
	print(" I bark")

class Lab(Dog, Animals):
	print("I also do fun")

d1 = Dog()
d1.Animal_routine()
d2 = Lab()