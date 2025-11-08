from random import randint
from turtle import Turtle,Screen
import random


is_game_on = False
screen = Screen()
screen.setup(height=400,width=500)
user_bet = screen.textinput(title="Make your bet",prompt="Which turtle will win the race? Enter a color : ")
color = ["red","orange","yellow","green","blue","purple"]
turtles = []


x=-230
y=-150
for i in range(0,6):
	t = Turtle(shape="turtle")
	t.penup()
	t.color(color[i])
	t.goto(x,y)
	turtles.append(t)
	y+=50

if user_bet:
	is_game_on = True
while is_game_on:
	for turtle in turtles:
		turtle.forward(randint(0,10))

		cordinates = turtle.position()
		if turtle.xcor()>230:
			if user_bet == turtle.pencolor():
				print(f"You won the bet!!!\n{turtle.pencolor()} won")
			else:
				print(f"You loss!!!\n{turtle.pencolor()} won")

			is_game_on = False




screen.exitonclick()