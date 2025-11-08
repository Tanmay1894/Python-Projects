from turtle import Turtle,Screen
import random
tim=Turtle()
tim.shape("turtle")
tim.color("red")
color=["green yellow","deep pink","yellow","dark violet","hot pink","blue"]
def different_shapes(side):
	for i in range(side):
		tim.forward(100)
		tim.right(360/side)

for sides in range(3, 11):
	different_shapes(sides)
	tim.color(random.choice(color))

screen=Screen()
screen.exitonclick()