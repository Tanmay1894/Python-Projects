import random


list = ["hello","morning","trimmer","night","home"]
word = list[random.randint(0,len(list)-1)]
#TODO 1:use a while loop to let the user guess again
placeholder = ""
for i in range(0,len(word)):
	placeholder += "_"
print(placeholder)
correct_letters=[]
game_over = False
while not game_over:
	user = input("Guess a word:\n").lower()
	#TODO 2: changed the for loop so that you keep the previous correct guess
	choice=""
	for i in word:
		if user==i:
			choice+=i
			correct_letters.append(user)
		elif i in correct_letters:
			choice+=i
		else:
			choice+="_"
	print(choice)

	if not "_" in choice:
		game_over=True