# class Student:
# 	def __init__(self, name, marks):
# 		self.name = name
# 		self.marks = marks
# 		# self.sub1 = sub1
# 		# self.sub2 = sub2
# 		# self.sub3 = sub3

# 	def avg_marks(self):
# 		sum = 0
# 		for i in self.marks:
# 			sum += i
# 		return sum / 3

# 	@staticmethod #methods where arguments are not required where you dont pass self
# 	def Hello():
# 		print("Hello")

# s1 = Student("Karan", [34, 45, 56])
# s1.Hello()
# print("Your Average Marks : " ,s1.avg_marks())

class Account:
	def __init__(self, bal, acc):
		self.balance = bal
		self.account_no = acc


	def debit(self, amount):
		self.balance = self.balance - amount
		print("Rs. ", amount, "was debited")

	def credit(self, amount):
		self.balance = self.balance - amount
		print("Rs. ", amount, "was credited")

	def printing_bal(self):
		print("Total remaining balance in your account is : ", self.balance)
acc1 = Account(10000, 12345)
acc1.debit(1000)
acc1.credit(100)
acc1.printing_bal()
