import random
# adding all letters ,numbers and sybols to seperate lists
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(',')', '+', '=', '-', '_','/']
numbers = [1,2,3,4,5,6,7,8,9,0]

#Collect user info regarding password 
print("Welcome to the PyPassword Generator")
n_letters = int(input("How many letters would you like in your password?\n"))
n_symbols = int(input("How many symbols would you like in your password?\n"))
n_numbers = int(input("How many numbers would you like in your password?\n"))

#using choices function to randomly select from given bunch of options with length specified in k
selected_letters = random.choices(letters, k=n_letters)
selected_symbols = random.choices(symbols, k=n_symbols)
selected_numbers = random.choices(numbers, k=n_numbers)

#creating final list which includes all randomnly picked items and combining them
final_list = selected_letters + selected_symbols +selected_numbers

#again using choices function 
user_password = []
user_password = random.choices(final_list, k = n_letters+n_symbols+n_numbers)

#as password has to be in form of string creating new var password
password = ""

for char in user_password:
    password += str(char)

print(f"Your Final PyPassword is: {password}")
