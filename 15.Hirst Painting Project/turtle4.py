import turtle as t
import random

tim = t.Turtle()
t.colormode(255)
tim.speed(50)

def change_color():
	r = random.randint(0,255)
	g = random.randint(0, 255)
	b = random.randint(0, 255)
	random_color = (r,g,b)
	return random_color

for i in range(0,360,10):
	tim.color(change_color())
	tim.circle(100)
	tim.left(10)