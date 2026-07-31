alphabets = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Encode/Decode\n").lower()
message = input("Type your message: \n").lower()

shift_no = int(input("Type the shift number: \n"))

def encode_func():
	Encoded_message = ""

	for letter in message:
		if letter not in alphabets:
			Encoded_message += letter
		else:
			position = alphabets.index(letter) + shift_no
			position %= len(alphabets)
			alpha_letter = alphabets[position]
			Encoded_message += alpha_letter

	print("Here is the encoded result: ", Encoded_message)

def decode_func():
	Decoded_message = ""

	for letter in message:
		if letter not in alphabets:
			Decoded_message += letter
		else:
			position = alphabets.index(letter) - shift_no
			position %= len(alphabets)
			alpha_letter = alphabets[position]
			Decoded_message += alpha_letter

	print("Here is the Decoded result: ", Decoded_message)

if direction == 'encode':
	encode_func()
else:
	decode_func()