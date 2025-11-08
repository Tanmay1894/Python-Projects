from operator import truediv
from random import randint
print("""▀█████████▄   ▄█          ▄████████  ▄████████    ▄█   ▄█▄      ▄█    ▄████████  ▄████████    ▄█   ▄█▄ 
  ███    ███ ███         ███    ███ ███    ███   ███ ▄███▀     ███   ███    ███ ███    ███   ███ ▄███▀ 
  ███    ███ ███         ███    ███ ███    █▀    ███▐██▀       ███   ███    ███ ███    █▀    ███▐██▀   
 ▄███▄▄▄██▀  ███         ███    ███ ███         ▄█████▀        ███   ███    ███ ███         ▄█████▀    
▀▀███▀▀▀██▄  ███       ▀███████████ ███        ▀▀█████▄        ███ ▀███████████ ███        ▀▀█████▄    
  ███    ██▄ ███         ███    ███ ███    █▄    ███▐██▄       ███   ███    ███ ███    █▄    ███▐██▄   
  ███    ███ ███▌    ▄   ███    ███ ███    ███   ███ ▀███▄     ███   ███    ███ ███    ███   ███ ▀███▄ 
▄█████████▀  █████▄▄██   ███    █▀  ████████▀    ███   ▀█▀ █▄ ▄███   ███    █▀  ████████▀    ███   ▀█▀ 
             ▀                                   ▀         ▀▀▀▀▀▀                            ▀         """)
def display(bot):
	print(f"Your card are {bot} and your score is : {total(bot)}")

def total(card):
	return sum(card)

def game():

	while True:
		cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
		player = []
		computer = []
		game = False
		start = input("Do you want to play Blackjack? Yes or No\n").lower()

		if start != "yes":
			print("Thanx for playing")
			break
		game = True
		for i in range(0, 2):
			player.append(cards[randint(0, len(cards) - 1)])
			computer.append(cards[randint(0, len(cards) - 1)])
		display(player)
		print(f"Computer first card is {computer[0]}")
		while game:
			hit_stand = input("Do you want to take one card or pass?'Yes' for Take and 'No' for Pass\n").lower()
			if hit_stand == "yes":
				player.append(cards[randint(0, len(cards) - 1)])
				display(player)
				if total(player) > 21:
					while 11 in player and total(player) > 21:
						player[player.index(11)] = 1
					if total(player) > 21:
						print(f"Computers card are {computer} and total score is : {total(computer)}")
						print("You Lose")
						game = False
			else:
				print(f"Computers card are {computer} and total score is : {total(computer)}")
				while total(computer) <= 17:
					print("Dealer making Hit:")
					computer.append(cards[randint(0, len(cards) - 1)])
					print(f"Computers card are {computer} and total score is : {total(computer)}")
					if total(computer) > 21:
						while 11 in computer and total(computer) > 21:
							computer[computer.index(11)] = 1
				if total(computer) > 21:
					print("You Won")
				elif total(computer) > total(player):
					print("you lose")
				elif total(computer) == total(player):
					print("its a draw")
				else:
					print("you won")
				game = False
		restart=input("Do you want to play again? Yes or No").lower()
		if restart!="yes":
			print("Thanx for playing")
			break


game()