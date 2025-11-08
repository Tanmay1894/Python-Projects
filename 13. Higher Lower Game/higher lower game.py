from data import data
import logo
import random




used_entries=[]
score=0
game=True
def selection():
	while True:
		num=random.choice(data)
		if num not in used_entries:
			used_entries.append(num)
			return num

def swap():
	global entry1,entry2
	entry1=entry2
	entry2=selection()
	print("\n"*100)
entry1=selection()
entry2=selection()
while game:
	print(logo.name)
	print(f"COMPARE A: {entry1['name']},{entry1['description']} from {entry1['nation']}")
	print(logo.vs)
	print(f"AGAINST B: {entry2['name']},{entry2['description']} from {entry2['nation']}")
	choice=input("Who has more Followers?A or B\n").lower()
	if (choice == "a") and (entry1['followers']>entry2['followers']):
		score+=1
		swap()
	elif (choice == "b") and (entry2['followers']>entry1['followers']):
		score+=1
		swap()
	else:
		print(f"Incorrect!!You lose\nYour score was {score}")
		game = False