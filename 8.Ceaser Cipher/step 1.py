
print('''                                                                  
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     `Y8 a8P_____88 I8[    "" ""     `Y8 88P'   "Y8  
8b         ,adPPPPP88 8PP"""""""  `"Y8ba,  ,adPPPPP88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 `"Ybbd8"' `"8bbdP"Y8  `"Ybbd8"' `"YbbdP"' `"8bbdP"Y8 88          
                                                           \n''')


def ceaser(text, shift):
	if direction == "decode":
		shift *= -1
	cipher = ""
	for a in text:

		if a not in alphabet:
			cipher += a
		else:
			shifted_position = alphabet.index(a) + shift
			shifted_position %= len(alphabet)
			cipher += alphabet[shifted_position]
	# or
	# index = alphabet.index(a)
	# proper_index = (index + shift) % 25
	# cipher += alphabet[proper_index]

	print(f"Encoded text is :\n{cipher}")

exit=True
while exit:
	alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
	direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
	text = input("Type your message:\n")
	shift = int(input("Type the shift number:\n"))

	ceaser(text,shift)
	restart=input("Do you wish to continue?yes or no:\n").lower()
	if restart =="no":
		exit = False