from turtle import Turtle

starting_position = [(0, 0), (-20, 0), (-40, 0)]
Up = 90
Down = 270
Left = 180
Right = 0
class Snake:
	def __init__(self):
		self.snake_segments = []
		self.create_snake()
		self.head = self.snake_segments[0]

	def create_snake(self):
		for position in starting_position:
			self.add_segments(position)

	def add_segments(self,position):
		turtle = Turtle(shape="square")
		turtle.color("white")
		turtle.penup()
		turtle.goto(position)
		self.snake_segments.append(turtle)

	def extend(self):
		self.add_segments(self.snake_segments[-1].position())

	def move(self):
		for seg in range(len(self.snake_segments) - 1, 0, -1):
			num1 = self.snake_segments[seg - 1].xcor()
			num2 = self.snake_segments[seg - 1].ycor()
			self.snake_segments[seg].goto(num1, num2)
		self.snake_segments[0].forward(10)



	def up(self):
		if self.head.heading() != Down:
			self.head.setheading(Up)
	def down(self):
		if self.head.heading() != Up:
			self.head.setheading(Down)
	def left(self):
		if self.head.heading() != Right:
			self.head.setheading(Left)
	def right(self):
		if self.head.heading() != Left:
			self.head.setheading(Right)