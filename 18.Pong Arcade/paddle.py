from turtle import Turtle


paddle_pos = [(-400, 0), (400, 0)]

class Paddle:
	def __init__(self):
		self.paddle = []
		self.create_paddle()
		self.centerline()


	def create_paddle(self):
		for slide in paddle_pos:
			turtle = Turtle(shape="square")
			turtle.color("white")
			turtle.penup()
			turtle.shapesize(stretch_len=1, stretch_wid=6)
			turtle.goto(slide)
			self.paddle.append(turtle)

	def move_up_left(self):
		new_y = self.paddle[0].ycor() + 20
		self.paddle[0].goto(self.paddle[0].xcor(), new_y)

	def move_down_left(self):
		new_y = self.paddle[0].ycor() - 20
		self.paddle[0].goto(self.paddle[0].xcor(), new_y)

	def move_up_right(self):
		new_y = self.paddle[1].ycor() + 20
		self.paddle[1].goto(self.paddle[1].xcor(), new_y)

	def move_down_right(self):
		new_y = self.paddle[1].ycor() - 20
		self.paddle[1].goto(self.paddle[1].xcor(), new_y)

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


