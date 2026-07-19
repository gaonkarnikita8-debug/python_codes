#num = 2
#print(type(num))
# num = 1
# num -= 2 #num = num - 2
# print(abs(num)) #abs function is used to remove negatives
# print(round(3.857,2))

def Employee(name, age, salary):
	return name,age ,salary

e1 = Employee('Carl', 35, 28911)
e2 = Employee('Sarah', 25, 38999)
e3 = Employee('John', 39, 45000)

employees = [e1,e2,e3]

def e_sort(name):
	return name
s_employees = sorted(employees, key = e_sort)
print(employees)

print(min(4,4))