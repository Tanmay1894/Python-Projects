import turtle as t
import random

tim = t.Turtle()
t.colormode(255)
tim.pensize(10)
tim.speed(5)

def change_color():
	r = random.randint(0,255)
	g = random.randint(0, 255)
	b = random.randint(0, 255)
	random_color = (r,g,b)
	return random_color

########### Challenge 4 - Random Walk ########
colours = ["CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]
a=[90,180,270,360]

while True:
	tim.forward(50)
	tim.setheading(random.choice(a))
	tim.color(change_color())

