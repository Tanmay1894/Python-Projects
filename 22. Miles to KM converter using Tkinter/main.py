from tkinter import *

window = Tk()
window.title("Miles to Km converter")
window.minsize(350,100)
window.config(padx=100,pady=20)

def converter():
	miles = float(input.get())
	km = miles*1.609
	label_4.config(text=f"{km}")

label_1 = Label(text="Miles")
label_1.grid(column=2,row=0)

label_2 = Label(text="is equal to")
label_2.grid(column=0,row=1)

label_3 = Label(text="Km")
label_3.grid(column=2,row=1)

label_4 = Label(text="0")
label_4.grid(column=1,row=1)

input = Entry(width=10)
input.grid(column=1,row=0)

button = Button(text="Calculate",command=converter)
button.grid(column=1,row=2)



window.mainloop()