#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
with open("D:/Tanmay/projects/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Letters/starting_letter.txt",mode="r+") as file:
	contents = file.read()
with open("D:/Tanmay/projects/Mail+Merge+Project+Start/Mail Merge Project Start/Input/Names/invited_names.txt",mode="r+") as file2:
	names = file2.readlines()
for x in names:
	striped_name = x.strip()
	names2 = contents.replace("[name]",striped_name)
	print(names2)
	with open(f"D:/Tanmay/projects/Mail+Merge+Project+Start/Mail Merge Project Start/Output/ReadyToSend/letter_for_{striped_name}.docx",mode="w") as completed_letter:
		completed_letter.write(names2)

