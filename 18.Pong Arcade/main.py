from turtle import Screen, turtles, Turtle
from paddle2 import Paddle
from ball import Ball
from scoreboard import Score
import time

# Set up the screen
screen = Screen()
screen.bgcolor("black")
screen.setup(900, 600)
screen.title("Pong")
screen.tracer(0)  # Disable automatic updates
screen.listen()

pos1 = (-400, 0)
pos2 = (400, 0)

paddle1 = Paddle(pos1)
paddle2 = Paddle(pos2)
ball = Ball()
score = Score()

# Key bindings
screen.onkey(paddle1.move_up, "w")
screen.onkey(paddle1.move_down, "s")
screen.onkey(paddle2.move_up, "Up")
screen.onkey(paddle2.move_down, "Down")

is_game_on = True

while is_game_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()

    #wall collision
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce()
    #paddle collision
    if (ball.distance(paddle1) < 60 and ball.xcor() < -380) or (ball.distance(paddle2) < 60 and ball.xcor() > 380):
        ball.bounce2()

    if ball.xcor() > 440:
        ball.reset_pos()
        score.l_score1()


    if ball.xcor() < -440:
        ball.reset_pos()
        score.r_score1()

