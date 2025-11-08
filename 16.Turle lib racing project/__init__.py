from turtle import Turtle,Screen


tim = Turtle()

def forward():
	tim.forward(5)
def back():
	tim.backward(5)
def clock():
	tim.right(5)
def anti_clock():
	tim.left(5)

def clear():
	tim.clear()
	tim.penup()
	tim.home()
	tim.pendown()

screen = Screen()
screen.listen()
# screen.onkey(key="space",fun=func)
screen.onkeypress(key="w",fun=forward)
screen.onkeypress(key="s",fun=back)
screen.onkeypress(key="a",fun=anti_clock)
screen.onkeypress(key="d",fun=clock)
screen.onkeypress(key="c",fun=clear)
screen.exitonclick()


