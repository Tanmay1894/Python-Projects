from turtle import Turtle




class Paddle(Turtle):
	def __init__(self,position):
		super().__init__()
		self.shape("square")
		self.color("white")
		self.shapesize(stretch_wid=6,stretch_len=1)
		self.penup()
		self.goto(position)


	def move_up(self):
		new_y = self.ycor() + 20
		self.goto(self.xcor(), new_y)

	def move_down(self):
		new_y = self.ycor() - 20
		self.goto(self.xcor(), new_y)

	def centerline(self):
		turtle = Turtle()
		turtle.color("white")
		turtle.pensize(5)
		turtle.hideturtle()
		turtle.speed(0)  # Speed up drawing

		for i in range(-280, 300, 60):  # Step increased to 60 for alternate dashes
			turtle.penup()
			turtle.goto(0, i)
			turtle.pendown()
			turtle.goto(0, i + 30)  # Draw a small line segment