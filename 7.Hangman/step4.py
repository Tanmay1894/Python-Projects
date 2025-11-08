

import random


list = ["hello","morning","trimmer","night","home"]
word = list[random.randint(0,len(list)-1)]


placeholder = ""
for i in range(0,len(word)):
	placeholder += "_"
print(placeholder)
correct_letters=[]
game_over = False
lives = 6
while not game_over:
	user = input("Guess a word:\n").lower()
	temp=correct_letters
	choice=""
	for i in word:
		if i==user:
			choice+=i
			correct_letters.append(user)
		elif i in correct_letters:
			choice+=i
		else:
			choice+="_"
	if user not in word:
		print(f"Wrong Guess\n{HANGMANPICS[6-lives]}")

		lives-=1
	if lives<0:
		game_over=True
	print(choice)


	if not "_" in choice:
		game_over=True