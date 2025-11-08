from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
try :
	data = pandas.read_csv("data/words_to_learn.csv")
	print("found")
except FileNotFoundError:
	data = pandas.read_csv("data/study.csv")
	print("other file")
finally:
	data_dict = data.to_dict(orient="records")
current_card = {}

def change_cards():
	global current_card,flip_timer
	window.after_cancel(flip_timer)
	current_card = random.choice(data_dict)
	canvas.itemconfig(canvas_image, image=front_image)
	canvas.itemconfig(language_text, text="Japanese",fill="black")
	canvas.itemconfig(card_text, text=current_card["Japanese"],fill="black")
	flip_timer = window.after(3000, func=flip_card)

def flip_card():
	canvas.itemconfig(canvas_image,image=back_image)
	canvas.itemconfig(language_text, text="English",fill="white")
	canvas.itemconfig(card_text, text=current_card["English"],fill="white")

def is_known():
	data_dict.remove(current_card)
	change_cards()
	new_data = pandas.DataFrame(data_dict)
	new_data.to_csv("data/words_to_learn.csv",index=False)

window = Tk()
window.title("Flash Card Capstone Project")
window.config(padx=50,pady=50,bg=BACKGROUND_COLOR)

flip_timer = window.after(3000,func=flip_card)

canvas = Canvas(height=526,width=800)
front_image = PhotoImage(file="images/card_front.png")
back_image = PhotoImage(file="images/card_back.png")
canvas_image = canvas.create_image(400,263,image=front_image)
language_text = canvas.create_text(400,150,text="",font=("Arial",40,"italic"))
card_text = canvas.create_text(400,263,text="",font=("Arial",60,"bold"))

canvas.config(bg=BACKGROUND_COLOR,highlightthickness=0)
canvas.grid(row=0,column=0,columnspan=2)

butt_image1 = PhotoImage(file="images/right.png")
butt_image2 = PhotoImage(file="images/wrong.png")
right_button = Button(image=butt_image1,highlightthickness=0,command=is_known)
right_button.grid(row=1,column=0)
wrong_button = Button(image=butt_image2,highlightthickness=0,command=change_cards)
wrong_button.grid(row=1,column=1)

change_cards()

window.mainloop()
