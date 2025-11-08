from turtle import Turtle

# Slide positions
slide_1 = [(-400, 50), (-400, 30), (-400, 10), (-400, -10), (-400, -30), (-400, -50)]
slide_2 = [(400, 50), (400, 30), (400, 10), (400, -10), (400, -30), (400, -50)]

UP = 90
DOWN = 270

class Slide:
    def __init__(self):
        self.slide_right = self.create_slide(slide_2)  # Right slide
        self.slide_left = self.create_slide(slide_1)   # Left slide

    def create_slide(self, positions):
        """Creates slide elements as square turtles."""
        slide = []
        for seg in positions:
            turtle = Turtle(shape="square")
            turtle.color("white")
            turtle.penup()
            turtle.goto(seg)
            slide.append(turtle)
        return slide

    def move_slide1_up(self):
        """Moves the left slide upwards."""
        for seg in range(len(self.slide_left) - 1, 0, -1):
            x = self.slide_left[seg - 1].xcor()
            y = self.slide_left[seg - 1].ycor()
            self.slide_left[seg].goto(x, y)
        self.slide_left[0].setheading(UP)
        self.slide_left[0].forward(20)

    def move_slide1_down(self):
        """Moves the left slide downwards."""
        for seg in range(0,len(self.slide_left) - 1, 1):
            x = self.slide_left[seg + 1].xcor()
            y = self.slide_left[seg + 1].ycor()
            self.slide_left[seg].goto(x, y)
        self.slide_left[len(self.slide_left) - 1].setheading(DOWN)
        self.slide_left[len(self.slide_left) - 1].forward(20)
