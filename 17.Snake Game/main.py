from turtle import Screen
import time
from snake import Snake
from food import Food
from scoreboard import Score

# Setup screen
screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)
screen.listen()

# Create snake instance
snake1 = Snake()
food = Food()
score = Score()


# Bind keys
screen.onkey(snake1.up, "Up")
screen.onkey(snake1.down, "Down")
screen.onkey(snake1.left, "Left")
screen.onkey(snake1.right, "Right")

# Game loop
game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake1.move()

    #collision
    if snake1.head.distance(food) < 15:
        food.refresh()
        score.refresh()
        snake1.extend()

    #collision with wall
    if snake1.head.xcor() > 280 or snake1.head.xcor() < -280 or snake1.head.ycor() > 280 or snake1.head.ycor() < -280:
        game_is_on = False
        score.over()

    #collision with its own body
    for seg in snake1.snake_segments[1:]:
        if snake1.head.distance(seg) < 10:
            game_is_on = False
            score.over()



        # if seg == snake1.head:
        #     pass
        # elif snake1.head.distance(seg) < 10:
        #     game_is_on=False
        #     score.over()

screen.exitonclick()
