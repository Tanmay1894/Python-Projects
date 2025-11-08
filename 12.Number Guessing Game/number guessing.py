from random import randint

print('''███╗   ██╗██╗   ██╗███╗   ███╗██████╗ ███████╗██████╗      ██████╗ ██╗   ██╗███████╗███████╗███████╗██╗███╗   ██╗ ██████╗      ██████╗  █████╗ ███╗   ███╗███████╗
████╗  ██║██║   ██║████╗ ████║██╔══██╗██╔════╝██╔══██╗    ██╔════╝ ██║   ██║██╔════╝██╔════╝██╔════╝██║████╗  ██║██╔════╝     ██╔════╝ ██╔══██╗████╗ ████║██╔════╝
██╔██╗ ██║██║   ██║██╔████╔██║██████╔╝█████╗  ██████╔╝    ██║  ███╗██║   ██║█████╗  ███████╗███████╗██║██╔██╗ ██║██║  ███╗    ██║  ███╗███████║██╔████╔██║█████╗  
██║╚██╗██║██║   ██║██║╚██╔╝██║██╔══██╗██╔══╝  ██╔══██╗    ██║   ██║██║   ██║██╔══╝  ╚════██║╚════██║██║██║╚██╗██║██║   ██║    ██║   ██║██╔══██║██║╚██╔╝██║██╔══╝  
██║ ╚████║╚██████╔╝██║ ╚═╝ ██║██████╔╝███████╗██║  ██║    ╚██████╔╝╚██████╔╝███████╗███████║███████║██║██║ ╚████║╚██████╔╝    ╚██████╔╝██║  ██║██║ ╚═╝ ██║███████╗
╚═╝  ╚═══╝ ╚═════╝ ╚═╝     ╚═╝╚═════╝ ╚══════╝╚═╝  ╚═╝     ╚═════╝  ╚═════╝ ╚══════╝╚══════╝╚══════╝╚═╝╚═╝  ╚═══╝ ╚═════╝      ╚═════╝ ╚═╝  ╚═╝╚═╝     ╚═╝╚══════╝
                                                                                                                                                                  ''')

stop = False
while not stop:
	print("Welcome to the number guessing game\nI am guessing a number between 1 and 100")
	difficulty = input("Choose a difficulty?Type easy or hard :\n").lower()
	if difficulty == "easy":
		lives = 10
		print(f"You are in easy mode you have {lives} lives")
	else:
		lives = 5
		print(f"You are in hard mode you have {lives} lives")
	number = randint(1, 100)
	while lives > 0:
		guess = int(input("Guess a number:\n"))
		if guess > number:
			print("Too High")
			lives -= 1
		elif guess < number:
			print("Too Low")
			lives -= 1
		else:
			print("Congratulation!!!You guessed the correct number")
			break
		print(f"Your {lives} are remaining.")
		if lives==0:
			print("You Lose")

	game = input("Do you want to play Again?Yes or No\n").lower()
	if game == "no":
		stop = True
	else:
		print("\n"*50)