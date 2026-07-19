
# n = 18
# F0 = 0
# F1 = 1
# # dumlist = []
# for fib in range(n):
# 		newfib = F0 + F1
# 		dumlist = newfib + F0 + F1 

# 		F0 = F1
# 		F1 = newfib
# print("The Fibonacci series is ",dumlist)

def Fib(n):
	if n<=1:
		return n
	else:
		return Fib(n-1) + Fib(n-2)
		
print(Fib(10))

