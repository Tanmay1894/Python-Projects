
from turtle import Turtle



class Score(Turtle):
	def __init__(self):
		super().__init__()
		self.color("white")
		self.hideturtle()
		self.penup()
		self.goto(0, 260)
		self.score = 0
		self.update()

	def update(self):
		self.clear()
		self.write(f"Score : {self.score}", False, align="center", font=('Arial', 20, 'normal'))

	def refresh(self):
		self.score+=1
		self.update()

	def over(self):
		self.goto(0,0)
		self.write("Game Over", False, align="center", font=('Arial', 20, 'normal'))





