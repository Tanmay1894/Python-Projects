import random
words = ["Hello","Morning","Trimmer","Night","Home"]
choice = words[random.randint(0,len(words))]
print(choice)
user = input("Guess a word:\n")
for i in choice:
	if user==i:
		print("Correct")
	else:
		print("Wrong")
#TODO 1: place holder as same size of words