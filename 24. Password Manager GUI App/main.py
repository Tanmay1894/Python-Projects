from tkinter import *
from tkinter import messagebox
from random import randint,choice,shuffle
import pyperclip
import json


# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
	letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
			   'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
			   'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
	numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
	symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

	password_letters = [choice(letters) for items in range(randint(8, 10)) ]
	password_numbers = [choice(numbers) for items in range(randint(2, 4))]
	password_symbols = [choice(symbols) for items in range(randint(2, 4))]

	password_list = password_letters + password_numbers + password_symbols
	shuffle(password_list)
	password = "".join(password_list)
	pyperclip.copy(password )

	entry3.delete(0, END)
	entry3.insert(0,password)
# ---------------------------- Search PASSWORD ------------------------------- #
def pass_search():
	try:
		with open("data.json","r") as file:
			data = json.load(file)

	except FileNotFoundError:
		messagebox.showerror(title="Error",message="There are no previous entries")
	else:
		key = entry1.get()
		if key in data:
			messagebox.showwarning(title=key,
								   message=f'Email:{data[key]["email"]}\nPassword:{data[key]["password"]}')
		else:
			messagebox.showwarning(title="a", message="File not found")


# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
	website = entry1.get()
	email = entry2.get()
	password = entry3.get()
	new_data = {
		website:{
			"email": email,
			"password": password
		}

	}

	if website=="" or email=="" or password=="":
		messagebox.showwarning(title="Missing Fields",message="You have left some field empty!")
	else:
		# is_ok = messagebox.askokcancel(title=website,message=f"These are the entered details:\n Email :{email}\n Password:{password}")
		# if is_ok:
		try:
			with open("data.json", "r") as file:
				data = json.load(file)
				data.update(new_data)
		except FileNotFoundError:
			with open("data.json", "w") as file_data:
				json.dump(new_data, file_data, indent=4)
		else:
			with open("data.json", "w") as file_data:
				json.dump(data, file_data, indent=4)
		finally:
			entry1.delete(0, "end")
			entry3.delete(0, "end")

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Password generator")
window.config(padx=20,pady=20)

canvas = Canvas(height=200,width=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100,100,image=lock_img)
canvas.grid(row=0,column=1)

label1 = Label(text="Website:")
label1.grid(row=1,column=0)
label2 = Label(text="Email/Username:")
label2.grid(row=2,column=0)
label3 = Label(text="Password:")
label3.grid(row=3,column=0)

entry1 = Entry(width=29)
entry1.grid(row=1,column=1,sticky="e")
entry1.focus()
entry2 = Entry(width=48)
entry2.grid(row=2,column=1,columnspan=2,sticky="e")
entry2.insert(0,"abc@gmail.com")
entry3 = Entry(width=29)
entry3.grid(row=3,column=1,sticky="e")

generate_button = Button(text="Generate Password",command=generate_password)
generate_button.grid(row=3,column=2,sticky="w")
search_button = Button(text="Search",width=14,command=pass_search)
search_button.grid(row=1,column=2,sticky="w")


add_button = Button(text="Add",width=40,command=save_password)
add_button.grid(row=4,column=1,columnspan=2,sticky="e")


window.mainloop()