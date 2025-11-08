import random
words = ["hello","morning","trimmer","night","home"]
choice = words[random.randint(0,len(words)-1)]
#TODO 1: place holder as same size of words
placeholder = ""
for i in range(0,len(choice)):
	placeholder += "_"
print(placeholder)
user = input("\nGuess a word:\n").lower()
#TODO 2: changed the correct words in place of place holders
for i in choice:
	if user==i:
		print(i,end="")
	else:
		print(end="_")
