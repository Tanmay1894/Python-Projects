def add(*args):#(**kwargs)
	sum = 0
	for n in args:
		sum+=n
	return sum

# print(add(1,2,3,4))
from tkinter import *
window = Tk()
window.title("My first GUI window")
window.minsize(800,500)
window.config(padx=100,pady=100)

my_label = Label(text="Hello", font=("Arial",24,"bold"))
my_label.grid(column=0,row=0)

def button_clicked():
	my_label.config(text=input.get())#my_label["Beautiful"]
butt = Button(text="Click Me",command=button_clicked)
butt.grid(column=1,row=1)

butt2 = Button(text="new button")
butt2.grid(column=2,row=0)

input = Entry(width=10)
input.grid(column=3,row=1)


window.mainloop()