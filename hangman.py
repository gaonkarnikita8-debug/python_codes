import random
import word_list
# Words = ['mouse', 'apple', 'zebra', 'roseland', 'party']
Words = word_list.words
hidden_word = random.choice(Words)
word_length = len(hidden_word)
# print("Computer guessed word: ", hidden_word)
wl = "-"*word_length
print(wl)

correct_word = []

game_over = False
timer = len("HANGMAN")
while not game_over:

	user_guess = input("Guess the Word/Letter\n").lower()
	user_guessed = ""

	for letter in hidden_word:
		
		if letter == user_guess:
			user_guessed += letter
			correct_word.append(user_guess)
			# print("The letters guessed = ", user_guessed)
		elif letter in correct_word:
			user_guessed += letter
		else:
			user_guessed += "-"
			
			# print("The letters guessed = ", user_guessed)
	
	print("Word to Guess: ", user_guessed)

	if user_guess not in hidden_word:
		timer -= 1
		if timer < 1:
			game_over = True
			print("You Lose! Game Over!")
			print("The correct word is: ", hidden_word)
			
	
	if "-" not in user_guessed:
		game_over = True
		print("You win!")
