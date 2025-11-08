import turtle
from turtle import Turtle

import pandas

data = pandas.read_csv("50_states.csv")


screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape((image))

# def get_mouse_click(x,y):
# 	print(x,y)
# turtle.onscreenclick(get_mouse_click)
# turtle.mainloop()
all_states = data.state.to_list()

count = 0
def state(name,x,y):
	tim = turtle.Turtle()
	tim.penup()
	tim.shape("circle")
	tim.goto(x,y)
	tim.hideturtle()
	tim.write(name)

while True:
	answer_state = screen.textinput(title=f"Guess the State {count}/50", prompt="What's another state name?")
	if answer_state=="exit":
		missing_state=[state for state in all_states ]
	if answer_state in data["state"].str.lower().values:
		row = data[data.state.str.lower() == answer_state].iloc[0]
		state(row.state,row.x,row.y)
		count+=1


screen.exitonclick()