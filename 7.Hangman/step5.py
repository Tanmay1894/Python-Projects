import hangman_words as hw
import Hangman_pics as hp
import random


print(hp.logo)
lives = 6
list = hw.list
word = list[random.randint(0, len(list) - 1)]

placeholder = ""
for i in range(0, len(word)):
	placeholder += "_"
print(f"Word - {placeholder}")

correct_letters = []
game_over = False

while not game_over:

	print(f"{hp.HANGMANPICS[6 - lives]}\nLives - {lives}")
	user = input("Guess a word:\n").lower()
	temp = correct_letters
	choice = ""
	if user in correct_letters:
		print(f"You already guessed {user}")

	for i in word:
		if i == user:
			choice += i
			correct_letters.append(user)
		elif i in correct_letters:
			choice += i
		else:
			choice += "_"
	print(choice)
	if user not in word:
		print(f"The letter '{user}' is not in the word\nYOU LOSE A LIFE\n")
		lives -= 1
	else:
		print("Correct Guess!!!")

	if lives < 0:
		print("**********************************YOU LOSE!!!**********************************")
		game_over = True

	if not "_" in choice:
		print("**********************************YOU WON!!!**********************************")
		game_over = True