import turtle

screen = turtle.Screen()
# Create a new turtle
text_turtle = turtle.Turtle()
text_turtle.hideturtle()  # Hides the turtle icon (optional)
text_turtle.penup()       # Don't draw lines
text_turtle.goto(100, 200)  # Move to a location

# Write some text
text_turtle.write("Texas", align="center", font=("Arial", 14, "normal"))


screen.exitonclick()